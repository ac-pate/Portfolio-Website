// Content collections. Every entry is a markdown file under src/content/<collection>/.
// The frontmatter fields below are the ones the old site used, so entries port over unchanged.
import { defineCollection, z } from "astro:content";
import { glob } from "astro/loaders";

const md = (dir: string) => glob({ pattern: "**/*.md", base: `./src/content/${dir}` });

// Dates were written by hand in the old site: "2025-09-01", a Date, or "" for ongoing.
const date = z.preprocess(
  (v) => (v === "" || v == null ? undefined : v),
  z.coerce.date().optional(),
);
const list = z.array(z.string()).default([]);
const text = z.preprocess((v) => (v == null ? "" : String(v)), z.string());

// Optional hand-set display fields, shared by every collection:
//   hero     media key for the big image or video at the top of the detail page ("none" hides it)
//   heroAlt  one sentence describing the hero
//   thumb    media key for the list thumbnail ("none" = text-only row); a video plays as a short silent loop
//   thumbFit "contain" shows the whole frame (diagrams) instead of cropping it to fill
//   thumbPos which part of a cropped thumbnail to keep, as CSS object-position, e.g. "50% 30%" (default is the centre)
//   role / with / stack   short facts printed beside the title
//   course   shown after the year in lists, e.g. "COMP 765, McGill"
//   order    lower numbers come first in the projects list and "Next" links
const media = {
  hero: text.default(""), heroAlt: text.default(""), thumb: text.default(""), thumbFit: z.enum(["cover", "contain"]).default("cover"), thumbPos: text.default(""),
  role: text.default(""), with: text.default(""), stack: text.default(""), course: text.default(""),
  order: z.number().default(100),
  image: text.default(""),
  coverImage: text.default(""),
  galleryImages: z.preprocess((v) => v ?? [], list),
  // gallery: the "More photos and clips" section at the bottom of the page. Each item is a media key (image or video) with a caption:
  //   gallery:
  //     - src: /crawlr/aruco.mp4
  //       caption: A camera on the floor tracks a marker on the rover.
  gallery: z.preprocess((v) => v ?? [], z.array(z.object({ src: z.string(), caption: text.default("") }))),
};

const projects = defineCollection({
  loader: md("projects"),
  schema: z.object({
    title: z.string(),
    description: text,
    startDate: date,
    endDate: date,
    date: date,
    term: text.default(""),
    tags: z.preprocess((v) => v ?? [], list),
    projectType: z.preprocess((v) => v ?? [], list),
    github: text.default(""),
    demo: text.default(""),
    report: text.default(""),
    // A research paper: a link (arXiv, publisher) or a PDF path. Shows as a "Paper" button.
    paper: text.default(""),
    // A slide deck to show at the top of the page: the name of a file in src/data/talks (without .json).
    talk: text.default(""),
    video: text.default(""),
    featured: z.boolean().default(false),
    status: text.default("completed"),
    ...media,
  }),
});

const jobs = defineCollection({
  loader: md("jobs"),
  schema: z.object({
    title: z.string(),
    company: z.string(),
    location: text.default(""),
    type: text.default(""),
    description: text,
    startDate: date,
    endDate: date,
    term: text.default(""),
    technologies: z.preprocess((v) => v ?? [], list),
    featured: z.boolean().default(false),
    ...media,
  }),
});

const education = defineCollection({
  loader: md("education"),
  schema: z.object({
    institution: z.string(),
    degree: z.string(),
    field: text.default(""),
    location: text.default(""),
    startDate: date,
    endDate: date,
    term: text.default(""),
    gpa: text.default(""),
    honors: z.preprocess((v) => v ?? [], list),
    coursework: z.preprocess((v) => v ?? [], list),
    image: text.default(""),
  }),
});

const extracurricular = defineCollection({
  loader: md("extracurricular"),
  schema: z.object({
    title: z.string(),
    description: text,
    type: text.default(""),
    award: text.default(""),
    location: text.default(""),
    link: text.default(""),
    startDate: date,
    endDate: date,
    term: text.default(""),
    tags: z.preprocess((v) => v ?? [], list),
    featured: z.boolean().default(false),
    ...media,
  }),
});

const volunteer = defineCollection({
  loader: md("volunteer"),
  schema: z.object({
    title: z.string(),
    organization: text.default(""),
    description: text,
    startDate: date,
    endDate: date,
    term: text.default(""),
    featured: z.boolean().default(false),
    ...media,
  }),
});

export const collections = { projects, jobs, education, extracurricular, volunteer };
