"""Tests for the web UI build gate.

Kebijakan yang dikunci di sini:

* ``chiper dashboard``  -> SELALU membangun UI (itu permintaan user) dan
  menulis penanda ``$CHIPER_HOME/.webui_enabled``.
* ``chiper update``     -> hanya membangun kalau penanda ada (default "auto"),
  atau kalau user memaksa lewat ``dashboard.build_on_update``.
* Disk nyaris penuh     -> berhenti dengan pesan yang jelas, bukan ratusan
  baris ``npm warn ENOSPC`` yang berakhir "✅ update finished".

Tanpa test ini, gate-nya gampang dikembalikan tanpa sadar ke perilaku lama
(build Vite di setiap update) oleh perubahan berikutnya.
"""

from pathlib import Path

import pytest

from chiper_cli import main as main_mod


@pytest.fixture(autouse=True)
def _isolated_home(tmp_path, monkeypatch):
    home = tmp_path / "chiper-home"
    home.mkdir()
    monkeypatch.setenv("CHIPER_HOME", str(home))
    monkeypatch.setattr(main_mod, "get_chiper_home", lambda: home)
    monkeypatch.setattr(main_mod, "_webui_marker_path", lambda: home / ".webui_enabled")
    return home


class TestMarker:
    def test_marker_absent_by_default(self, _isolated_home):
        assert main_mod.webui_enabled() is False

    def test_mark_then_enabled(self, _isolated_home):
        main_mod.mark_webui_enabled()
        assert (_isolated_home / ".webui_enabled").exists()
        assert main_mod.webui_enabled() is True

    def test_mark_is_idempotent(self, _isolated_home):
        main_mod.mark_webui_enabled()
        main_mod.mark_webui_enabled()
        assert main_mod.webui_enabled() is True

    def test_unwritable_home_does_not_raise(self, tmp_path, monkeypatch):
        # Penanda bersifat best-effort: gagal tulis tidak boleh mematikan
        # dashboard yang sudah berhasil dibangun.
        bad = tmp_path / "nope" / "deeper"
        monkeypatch.setattr(main_mod, "_webui_marker_path", lambda: bad / ".webui_enabled")
        monkeypatch.setattr(main_mod, "get_chiper_home", lambda: bad)
        # Paksa write_text gagal — mkdir(parents=True) akan membuat folder,
        # jadi satu-satunya cara realistis meniru disk penuh / read-only.
        import pathlib

        real_write_text = pathlib.Path.write_text

        def boom(self, *a, **k):
            if self.name == ".webui_enabled":
                raise OSError(28, "No space left on device")
            return real_write_text(self, *a, **k)

        monkeypatch.setattr(pathlib.Path, "write_text", boom)
        main_mod.mark_webui_enabled()  # tidak boleh melempar
        monkeypatch.setattr(pathlib.Path, "write_text", real_write_text)
        assert main_mod.webui_enabled() is False


class TestUpdateGate:
    def _patch_config(self, monkeypatch, value):
        from chiper_cli import config as config_mod

        real_load = config_mod.load_config

        def fake_load(*a, **k):
            cfg = real_load(*a, **k) or {}
            if isinstance(cfg, dict):
                cfg = {**cfg, "dashboard": {**(cfg.get("dashboard") or {}), "build_on_update": value}}
            return cfg

        monkeypatch.setattr(config_mod, "load_config", fake_load)

    def test_auto_without_marker_skips_build(self, monkeypatch, _isolated_home):
        self._patch_config(monkeypatch, "auto")
        assert main_mod._should_build_web_ui_on_update() is False

    def test_auto_with_marker_builds(self, monkeypatch, _isolated_home):
        self._patch_config(monkeypatch, "auto")
        main_mod.mark_webui_enabled()
        assert main_mod._should_build_web_ui_on_update() is True

    def test_forced_true_always_builds(self, monkeypatch, _isolated_home):
        self._patch_config(monkeypatch, True)
        assert main_mod._should_build_web_ui_on_update() is True

    def test_forced_false_never_builds(self, monkeypatch, _isolated_home):
        self._patch_config(monkeypatch, False)
        main_mod.mark_webui_enabled()
        assert main_mod._should_build_web_ui_on_update() is False

    def test_string_true_is_honoured(self, monkeypatch, _isolated_home):
        # `chiper config set dashboard.build_on_update true` menulis string.
        self._patch_config(monkeypatch, "true")
        assert main_mod._should_build_web_ui_on_update() is True

    def test_broken_config_falls_back_to_marker(self, monkeypatch, _isolated_home):
        from chiper_cli import config as config_mod

        def boom(*a, **k):
            raise RuntimeError("config rusak")

        monkeypatch.setattr(config_mod, "load_config", boom)
        assert main_mod._should_build_web_ui_on_update() is False
        main_mod.mark_webui_enabled()
        assert main_mod._should_build_web_ui_on_update() is True


class TestDiskPreflight:
    def test_passes_with_plenty_of_space(self, tmp_path, monkeypatch):
        monkeypatch.setattr(main_mod, "_free_disk_mb", lambda _p: 50_000)
        said = []
        assert main_mod._web_ui_disk_preflight(tmp_path, fatal=False, say=said.append) is True
        assert said == []

    def test_blocks_when_disk_full_and_explains(self, tmp_path, monkeypatch):
        monkeypatch.setattr(main_mod, "_free_disk_mb", lambda _p: 12)
        said = []
        ok = main_mod._web_ui_disk_preflight(tmp_path, fatal=False, say=said.append)
        assert ok is False
        joined = "\n".join(said)
        assert "12 MB" in joined
        assert "npm cache clean" in joined

    def test_unknown_free_space_does_not_block(self, tmp_path, monkeypatch):
        # -1 = tidak bisa dibaca (mis. path aneh). Jangan blok build karenanya.
        monkeypatch.setattr(main_mod, "_free_disk_mb", lambda _p: -1)
        said = []
        assert main_mod._web_ui_disk_preflight(tmp_path, fatal=False, say=said.append) is True

    def test_fatal_uses_error_marker(self, tmp_path, monkeypatch):
        monkeypatch.setattr(main_mod, "_free_disk_mb", lambda _p: 1)
        said = []
        main_mod._web_ui_disk_preflight(tmp_path, fatal=True, say=said.append)
        assert said[0].lstrip().startswith("✗")


class TestBuildWebUISkipsEarlyWhenFull:
    def test_build_returns_false_without_touching_npm(self, tmp_path, monkeypatch):
        """Preflight harus jalan SEBELUM npm install, bukan sesudah."""
        web_dir = tmp_path / "web"
        (web_dir / "src").mkdir(parents=True)
        (web_dir / "package.json").write_text("{}", encoding="utf-8")
        (web_dir / "src" / "App.tsx").write_text("//", encoding="utf-8")

        monkeypatch.setattr(main_mod.shutil, "which", lambda name: "/usr/bin/npm")
        monkeypatch.setattr(main_mod, "_free_disk_mb", lambda _p: 5)

        called = {"npm": False}

        def fake_npm_install(*a, **k):
            called["npm"] = True
            raise AssertionError("npm install tidak boleh dipanggil saat disk penuh")

        monkeypatch.setattr(main_mod, "_run_npm_install_deterministic", fake_npm_install)

        assert main_mod._build_web_ui(web_dir) is False
        assert called["npm"] is False
