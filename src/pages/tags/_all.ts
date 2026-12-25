// Everything that carries tags, flattened for the tag pages.
import { getCollection } from "astro:content";
import { byNewest, byOrder, dateRange, entryTags, tagSlug, year } from "../../site";

export type Tagged = { href: string; thumb: string; fit?: string; meta: string; title: string; sub?: string; description: string; tags: string[] };

export async function allTagged(): Promise<Tagged[]> {
  const projects = (await getCollection("projects")).sort(byOrder).map((p) => ({
    href: `/projects/${p.id}`, thumb: p.data.thumb || p.data.image || p.data.coverImage, fit: p.data.thumbFit,
    meta: [year(p.data.endDate ?? p.data.startDate ?? p.data.date), p.data.course].filter(Boolean).join(" · "),
    title: p.data.title, description: p.data.description, tags: entryTags(p.data) }));
  const jobs = (await getCollection("jobs")).sort(byNewest).map((j) => ({
    href: `/experience/${j.id}`, thumb: j.data.thumb || j.data.image || j.data.coverImage,
    meta: dateRange(j.data.startDate, j.data.endDate, true), title: j.data.title, sub: j.data.company,
    description: j.data.description, tags: entryTags(j.data) }));
  const acts = (await getCollection("extracurricular")).sort(byNewest).map((c) => ({
    href: `/activities/${c.id}`, thumb: c.data.thumb || c.data.image || c.data.coverImage,
    meta: dateRange(c.data.startDate, c.data.endDate), title: c.data.title, sub: c.data.award,
    description: c.data.description, tags: entryTags(c.data) }));
  return [...projects, ...jobs, ...acts];
}

// slug -> { name, items }. The name is the most common spelling of the tag.
export async function tagIndex() {
  const map = new Map<string, { names: Map<string, number>; items: Tagged[] }>();
  for (const e of await allTagged()) for (const t of e.tags) {
    const s = tagSlug(t); if (!s) continue;
    const g = map.get(s) ?? { names: new Map(), items: [] };
    g.names.set(t, (g.names.get(t) ?? 0) + 1); if (!g.items.includes(e)) g.items.push(e); map.set(s, g);
  }
  return [...map].map(([slug, g]) => ({ slug, name: [...g.names].sort((a, b) => b[1] - a[1])[0][0], items: g.items }))
    .sort((a, b) => b.items.length - a.items.length || a.name.localeCompare(b.name));
}
