export interface WorkListItem {
  name: string
  meta?: string
  tags?: string[]
  link?: string
  slug?: string
}

export interface WorkGroup {
  heading: string
  items: string[]
}

export interface WorkSection {
  id: string
  no: string
  title: string
  tagline: string
  items?: WorkListItem[]
  groups?: WorkGroup[]
  awards?: string[]
  footer?: string
}

export interface WorksLang {
  title: string
  closeLabel: string
  openLabel: string
  hint: string
  awardsLabel: string
  visitLabel: string
  detailPlaceholder: string
  phImageLabel: string
  phButtonLabel: string
  countLabel: (n: number) => string
  sections: WorkSection[]
}

const ARCHIVE_SECTIONS: WorkSection[] = [
  {
    id: 'identity',
    no: '01',
    title: 'Branding & Identity',
    tagline: 'Selected visual identities',
    items: [
      { name: 'TEMPTATION', slug: 'temptation', meta: 'Branding · Logo · Brand Guide' },
      { name: 'Straight Club — Fantasy Album', slug: 'straight-club-fantasy-album', meta: 'Branding · Logo · Visual Identity' },
      { name: 'H.Y.O.I.D — Era Bodoh Album', slug: 'hyoid-era-bodoh', meta: 'Album Artwork · Visual Identity' },
    ],
  },
  {
    id: 'campaign',
    no: '02',
    title: 'Campaign & Social',
    tagline: 'Digital-first visual communication',
    items: [
      { name: 'Zozo Garden', slug: 'zozo-garden', meta: 'Social Media · Photo & Video' },
      { name: 'Nuju Coffee', slug: 'nuju-coffee', meta: 'Social Media · Photo & Video' },
      { name: 'HIGHVOLSTAGE', slug: 'highvolstage', meta: 'Event · Social Media · Merchandise' },
    ],
  },
  {
    id: 'motion',
    no: '03',
    title: 'Motion & Moving Image',
    tagline: 'Motion design · Video editing',
    items: [
      { name: 'Artikata', slug: 'artikata', meta: 'Motion · Videotron' },
      { name: 'Samara', slug: 'samara', meta: 'Motion · Videotron' },
      { name: 'Instruktur Senang', slug: 'instruktur-senang', meta: 'Motion · Videotron' },
    ],
    footer: 'Selected motion and video works from the archived portfolio',
  },
  {
    id: 'misc',
    no: '04',
    title: 'Other Visual Works',
    tagline: 'Typography · Merchandise · Experiments',
    items: [
      { name: 'Typography & Color Studies', slug: 'typography-color-studies', meta: 'Personal exploration' },
      { name: 'Merchandise & T-shirt', slug: 'merchandise-t-shirt', meta: 'Apparel · Graphic application' },
      { name: 'Sticker & Visual Campaign', slug: 'sticker-visual-campaign', meta: 'Graphic design' },
    ],
  },
]

export const WORKS: Record<'zh' | 'en', WorksLang> = {
  zh: {
    title: 'Selected Works',
    closeLabel: 'Tutup',
    openLabel: 'Buka karya',
    hint: 'Scroll untuk lanjut',
    awardsLabel: 'Awards',
    visitLabel: 'Lihat karya',
    detailPlaceholder: 'Detail project dari arsip portfolio akan ditambahkan di sini.',
    phImageLabel: 'Image / Video',
    phButtonLabel: 'Project link',
    countLabel: (n) => `${n} karya`,
    sections: ARCHIVE_SECTIONS,
  },
  en: {
    title: 'Selected Works',
    closeLabel: 'Close',
    openLabel: 'Explore work',
    hint: 'Keep scrolling',
    awardsLabel: 'Awards',
    visitLabel: 'View project',
    detailPlaceholder: 'Project details from the archived portfolio will be added here.',
    phImageLabel: 'Image / Video',
    phButtonLabel: 'Project link',
    countLabel: (n) => `${n} works`,
    sections: ARCHIVE_SECTIONS,
  },
}

export const SECTION_COVERS: Record<string, string> = {
  identity: `${import.meta.env.BASE_URL}works/covers/ad.jpg`,
  campaign: `${import.meta.env.BASE_URL}works/covers/maker.jpg`,
  motion: `${import.meta.env.BASE_URL}works/covers/product.jpg`,
  misc: `${import.meta.env.BASE_URL}works/covers/graphics.jpg`,
}

export function sectionCount(section: WorkSection): number {
  if (section.items) return section.items.length
  if (section.groups) return section.groups.reduce((count, group) => count + group.items.length, 0)
  return 0
}
