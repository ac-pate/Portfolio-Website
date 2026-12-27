// Site-wide facts and small helpers used by every page.
// Change personal details, nav items and the home page text here.
import mediaJson from "./data/media.json";

export const site = {
  name: "Achal Patel",
  url: "https://achalpatel.xyz",
  description:
    "Achal Patel works on robot learning: a two-armed mobile robot trained by imitation, and a video world model for testing its policies.",
  email: "achalypatel3403@gmail.com",
  github: "https://github.com/ac-pate",
  linkedin: "https://www.linkedin.com/in/achal-patel-3ab6b7270",
  // Where the 2025 version of the site lives once the domain moves. Empty hides the footer link.
  archiveUrl: "https://undergrad.achalpatel.xyz/",
  updated: "December 2026",
};

export const nav = [
  { label: "Projects", href: "/projects" },
  { label: "Experience", href: "/experience" },
  { label: "Activities", href: "/activities" },
  { label: "Hands on", href: "/hands-on" },
  { label: "About", href: "/about" },
  { label: "CV", href: "/Achal-Patel-CV.pdf" },
];

// ---------- media ----------
export type Media = {
  type: "image" | "video" | "file";
  src: string; thumb?: string; poster?: string;
  width?: number; height?: number; duration?: number; loop?: boolean;
};
const media = mediaJson as Record<string, Media>;
/** Look up the converted web file for an original path such as /images/uploads/x.jpg. */
export const getMedia = (key?: string): Media | undefined => (key ? media[key] : undefined);

// ---------- dates ----------
const MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
export const monthYear = (d?: Date) => (d ? `${MONTHS[d.getUTCMonth()]} ${d.getUTCFullYear()}` : "");
/** "Sep 2024 to Apr 2026", "Sep 2024 to now", or a single month when both ends match. */
export function dateRange(start?: Date, end?: Date, ongoing = false) {
  const future = end && end.getTime() > Date.now();
  const a = monthYear(start), b = end ? monthYear(end) + (future ? " (expected)" : "") : ongoing ? "now" : "";
  if (!a) return b;
  return !b || a === b ? a : `${a} to ${b}`;
}
export const year = (d?: Date) => (d ? String(d.getUTCFullYear()) : "");
export const byNewest = <T extends { data: { startDate?: Date; endDate?: Date; date?: Date } }>(a: T, b: T) =>
  (b.data.endDate ?? b.data.startDate ?? b.data.date ?? new Date(0)).getTime() -
  (a.data.endDate ?? a.data.startDate ?? a.data.date ?? new Date(0)).getTime();

/** mm:ss for a clip length in seconds. */
export const clock = (s = 0) => `${Math.floor(s / 60)}:${String(Math.round(s % 60)).padStart(2, "0")}`;

/** Projects in display order: hand-set `order` first, then newest first. */
export const byOrder = <T extends { data: { order: number; startDate?: Date; endDate?: Date; date?: Date } }>(a: T, b: T) =>
  a.data.order - b.data.order || byNewest(a, b);

// Tags. An entry's tags are its `tags` (projects, activities) or `technologies` (jobs).
// Every tag links to /tags/<slug>, which lists everything that carries it.
// Descriptions may mark a phrase with **two stars** to set it bold in lists and page ledes.
export const rich = (s = "") => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/\*\*(.+?)\*\*/g, "<b>$1</b>");
export const plain = (s = "") => s.replace(/\*\*/g, "");
export const tagSlug = (t: string) => t.toLowerCase().replace(/\+/g, "p").replace(/#/g, "sharp").replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "").replace(/^ros-?2$/, "ros2");
export const entryTags = (d: any): string[] => {
  const seen = new Set<string>();
  return [...(d.tags ?? []), ...(d.technologies ?? [])].map((t: any) => String(t).trim())
    .filter((t) => t && tagSlug(t) && !seen.has(tagSlug(t)) && !!seen.add(tagSlug(t)));
};
