import { motion } from 'framer-motion'
import { FOCUS_POINTS } from '../data/focusPoints'

interface ResumeEntry {
  period: string
  place: string
  role?: string
  points?: string[]
}

const ENTRIES: ResumeEntry[] = [
  { period: '2017 – 2019', place: 'MAN 1 Bandar Lampung', role: 'High School' },
  { period: '2020 –', place: 'Universitas Bandar Lampung', role: 'Higher Education · archived portfolio entry' },
  {
    period: '2019 – Present',
    place: 'Independent / Freelance',
    role: 'Graphic Designer · Motion Designer · Video Editor',
    points: ['Working across visual identity, art direction, social media design, motion design, and video editing.'],
  },
  {
    period: '2022 – 2023',
    place: 'Nuju Creative',
    role: 'Editor',
    points: ['Content editing for Nuju Coffee and Zozo Garden.', 'Social media, photo, and video content.'],
  },
  {
    period: '2023',
    place: 'Temptation',
    role: 'Creative Director · Graphic Designer',
    points: ['Creative direction and visual design.', 'Branding and identity development.'],
  },
]

const EASE = [0.22, 1, 0.36, 1]
const containerV = { hidden: {}, show: { transition: { staggerChildren: 0.09, delayChildren: 0.04 } } }
const itemV = {
  hidden: { opacity: 0, y: 26 },
  show: { opacity: 1, y: 0, transition: { duration: 0.75, ease: EASE } },
}
const POINT_ORDER = FOCUS_POINTS

function Entry({ entry, index }: { entry: ResumeEntry; index: number }) {
  return (
    <motion.div className="tl-entry" data-point={POINT_ORDER[index]} variants={containerV} initial="hidden" whileInView="show" viewport={{ once: true, margin: '-12% 0px -12% 0px' }}>
      <motion.span className="tl-dot" variants={itemV} aria-hidden="true" />
      <div className="tl-body">
        <motion.div className="tl-period" variants={itemV}>{entry.period}</motion.div>
        <motion.div className="tl-head" variants={itemV}><h3 className="tl-place">{entry.place}</h3></motion.div>
        {entry.role && <motion.div className="tl-role" variants={itemV}>{entry.role}</motion.div>}
        {entry.points && <motion.ul className="tl-points" variants={itemV}>{entry.points.map((point, i) => <li key={i}>{point}</li>)}</motion.ul>}
      </div>
    </motion.div>
  )
}

export default function Resume() {
  return (
    <section className="resume" lang="en">
      <motion.h2 className="resume-title" initial={{ opacity: 0, y: 20 }} whileInView={{ opacity: 1, y: 0 }} viewport={{ once: true, margin: '-10% 0px' }} transition={{ duration: 0.7, ease: EASE }}>
        Résumé
      </motion.h2>
      <div className="timeline">{ENTRIES.map((entry, index) => <Entry key={index} entry={entry} index={index} />)}</div>
    </section>
  )
}
