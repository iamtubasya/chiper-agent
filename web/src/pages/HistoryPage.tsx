import { useCallback, useEffect, useMemo, useState } from "react";
import { History, RefreshCw, Search, Activity, Clock } from "lucide-react";
import { api } from "@/lib/api";
import type { SkillHistoryEvent, SkillHistoryStats } from "@/lib/api";
import { Card, CardContent, CardHeader, CardTitle } from "@chiper-research/ui/ui/components/card";
import { Badge } from "@chiper-research/ui/ui/components/badge";
import { Button } from "@chiper-research/ui/ui/components/button";
import { Input } from "@chiper-research/ui/ui/components/input";
import { Spinner } from "@chiper-research/ui/ui/components/spinner";
import { usePageHeader } from "@/contexts/usePageHeader";

/* ------------------------------------------------------------------ */
/*  Helpers                                                            */
/* ------------------------------------------------------------------ */

function shortTime(ts: string | undefined | null): string {
  if (!ts) return "—";
  const d = new Date(ts);
  if (Number.isNaN(d.getTime())) return ts.slice(0, 19).replace("T", " ");
  const pad = (n: number) => String(n).padStart(2, "0");
  return `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())} ${pad(d.getHours())}:${pad(d.getMinutes())}`;
}

const ACTION_TONE: Record<string, string> = {
  view: "bg-sky-500/15 text-sky-300 border-sky-500/30",
  use: "bg-emerald-500/15 text-emerald-300 border-emerald-500/30",
  patch: "bg-amber-500/15 text-amber-300 border-amber-500/30",
};

/* ------------------------------------------------------------------ */
/*  Page                                                               */
/* ------------------------------------------------------------------ */

export default function HistoryPage() {
  const [events, setEvents] = useState<SkillHistoryEvent[]>([]);
  const [stats, setStats] = useState<SkillHistoryStats | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [filter, setFilter] = useState("");
  const [action, setAction] = useState<string>("");
  const { setEnd } = usePageHeader();

  const load = useCallback(async () => {
    setLoading(true);
    setError(null);
    try {
      const [hist, st] = await Promise.all([
        api.getSkillHistory({ limit: 300, skill: filter || undefined, action: action || undefined }),
        api.getSkillStats(),
      ]);
      setEvents(hist.items);
      setStats(st);
    } catch (e) {
      setError(e instanceof Error ? e.message : String(e));
    } finally {
      setLoading(false);
    }
  }, [filter, action]);

  useEffect(() => {
    void load();
  }, [load]);

  useEffect(() => {
    setEnd(
      <Button outlined size="sm" onClick={() => void load()} disabled={loading}>
        {loading ? <Spinner className="size-4" /> : <RefreshCw className="size-4" />}
        <span className="ml-2">Refresh</span>
      </Button>,
    );
    return () => setEnd(null);
  }, [load, loading, setEnd]);

  const topSkills = useMemo(
    () => Object.entries(stats?.by_skill ?? {}).slice(0, 8),
    [stats],
  );

  return (
    <div className="flex min-h-0 flex-1 flex-col gap-4 overflow-y-auto p-4">
      {/* Ringkasan */}
      <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-4">
        <Card>
          <CardHeader className="pb-1">
            <CardTitle className="flex items-center gap-2 text-xs font-normal text-muted-foreground">
              <Activity className="size-3.5" /> Total kejadian
            </CardTitle>
          </CardHeader>
          <CardContent className="text-2xl font-semibold">{stats?.total ?? "—"}</CardContent>
        </Card>
        <Card>
          <CardHeader className="pb-1">
            <CardTitle className="flex items-center gap-2 text-xs font-normal text-muted-foreground">
              <History className="size-3.5" /> Skill unik
            </CardTitle>
          </CardHeader>
          <CardContent className="text-2xl font-semibold">
            {stats ? Object.keys(stats.by_skill).length : "—"}
          </CardContent>
        </Card>
        <Card>
          <CardHeader className="pb-1">
            <CardTitle className="flex items-center gap-2 text-xs font-normal text-muted-foreground">
              <Clock className="size-3.5" /> Pertama
            </CardTitle>
          </CardHeader>
          <CardContent className="text-sm font-medium">{shortTime(stats?.first)}</CardContent>
        </Card>
        <Card>
          <CardHeader className="pb-1">
            <CardTitle className="flex items-center gap-2 text-xs font-normal text-muted-foreground">
              <Clock className="size-3.5" /> Terakhir
            </CardTitle>
          </CardHeader>
          <CardContent className="text-sm font-medium">{shortTime(stats?.last)}</CardContent>
        </Card>
      </div>

      {/* Top skill */}
      {topSkills.length > 0 && (
        <Card>
          <CardHeader className="pb-2">
            <CardTitle className="text-sm">Paling sering dipanggil</CardTitle>
          </CardHeader>
          <CardContent className="flex flex-wrap gap-2">
            {topSkills.map(([name, count]) => (
              <Badge key={name} tone="outline" className="font-mono text-xs">
                {name} <span className="ml-1 opacity-60">×{count}</span>
              </Badge>
            ))}
          </CardContent>
        </Card>
      )}

      {/* Filter */}
      <div className="flex flex-wrap items-center gap-2">
        <div className="relative min-w-56 flex-1">
          <Search className="absolute left-2.5 top-1/2 size-4 -translate-y-1/2 text-muted-foreground" />
          <Input
            value={filter}
            onChange={(e) => setFilter(e.target.value)}
            placeholder="Filter nama skill…"
            className="pl-8"
          />
        </div>
        {["", "view", "use", "patch"].map((a) => (
          <Button
            key={a || "all"}
            size="sm"
            outlined={action !== a}
            onClick={() => setAction(a)}
          >
            {a || "semua"}
          </Button>
        ))}
      </div>

      {/* Tabel riwayat */}
      <Card className="min-h-0">
        <CardHeader className="pb-2">
          <CardTitle className="flex items-center gap-2 text-sm">
            <History className="size-4" /> Riwayat pemanggilan
            <span className="ml-auto text-xs font-normal text-muted-foreground">
              {events.length} baris
            </span>
          </CardTitle>
        </CardHeader>
        <CardContent className="p-0">
          {loading && events.length === 0 ? (
            <div className="flex items-center justify-center gap-2 p-8 text-sm text-muted-foreground">
              <Spinner className="size-4" /> memuat…
            </div>
          ) : error ? (
            <div className="p-6 text-sm text-destructive">{error}</div>
          ) : events.length === 0 ? (
            <div className="p-6 text-sm text-muted-foreground">
              Belum ada kejadian tercatat. Log terisi otomatis setiap skill dipanggil
              (<code>skill_view</code> / <code>skill_manage</code>).
            </div>
          ) : (
            <div className="max-h-[55vh] overflow-auto">
              <table className="w-full text-left text-sm">
                <thead className="sticky top-0 z-10 bg-background/95 backdrop-blur">
                  <tr className="border-b text-xs uppercase tracking-wide text-muted-foreground">
                    <th className="px-3 py-2 font-medium">Waktu</th>
                    <th className="px-3 py-2 font-medium">Aksi</th>
                    <th className="px-3 py-2 font-medium">Skill</th>
                    <th className="px-3 py-2 font-medium">File</th>
                  </tr>
                </thead>
                <tbody>
                  {events.map((e, i) => (
                    <tr key={`${e.ts}-${e.skill}-${i}`} className="border-b last:border-0 hover:bg-muted/40">
                      <td className="whitespace-nowrap px-3 py-1.5 font-mono text-xs text-muted-foreground">
                        {shortTime(e.ts)}
                      </td>
                      <td className="px-3 py-1.5">
                        <span
                          className={`inline-block rounded border px-1.5 py-0.5 text-[11px] ${
                            ACTION_TONE[e.action] ?? "bg-muted text-muted-foreground"
                          }`}
                        >
                          {e.action}
                        </span>
                      </td>
                      <td className="px-3 py-1.5 font-mono text-xs">{e.skill}</td>
                      <td className="max-w-72 truncate px-3 py-1.5 text-xs text-muted-foreground" title={e.file}>
                        {e.file ?? "—"}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </CardContent>
      </Card>
    </div>
  );
}
