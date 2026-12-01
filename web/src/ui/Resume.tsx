import { motion } from 'framer-motion'
import { FOCUS_POINTS } from '../data/focusPoints'

interface ResumeEntry {
  period: string
  place: string
  role?: string
  points?: string[]
}

const RESUME: Record<'en' | 'zh', { title: string; entries: ResumeEntry[] }> = {
  en: {
    title: 'Résumé',
    entries: [
      {
        period: '2017 – 2019',
        place: 'MAN 1 Bandar Lampung',
        role: 'High School',
      },
      {
        period: '2020 –',
        place: 'Universitas Bandar Lampung',
        role: 'Higher Education · archived portfolio entry',
      },
      {
        period: '2019 – Present',
        place: 'Independent / Freelance',
        role: 'Graphic Designer · Motion Designer · Video Editor',
        points: [
          'Working across visual identity, art direction, social media design, motion design, and video editing.',
        ],
      },
      {
        period: '2022 – 2023',
        place: 'Nuju Creative',
        role: 'Editor',
        points: [
          'Content editing for Nuju Coffee and Zozo Garden.',
          'Social media, photo, and video content.',
        ],
      },
      {
        period: '2023',
        place: 'Temptation',
        role: 'Creative Director · Graphic Designer',
        points: [
          'Creative direction and visual design.',
          'Branding and identity development.',
        ],
      },
    ],
  },
  zh: {
    title: 'Résumé',
    entries: [
      {
        period: '2017 – 2019',
        place: 'MAN 1 Bandar Lampung',
        role: '高中教育',
      },
      {
        period: '2020 –',
        place: 'Universitas Bandar Lampung',
        role: '大学教育 · 来自旧版作品集的记录',
      },
      {
        period: '2019 – 至今',
        place: 'Independent / Freelance',
        role: '平面设计师 · 动效设计师 · 视频剪辑师',
        points: [
          '涉及视觉识别、艺术指导、社交媒体设计、动态设计与视频剪辑。',
        ],
      },
      {
        period: '2022 – 2023',
        place: 'Nuju Creative',
        role: '剪辑师',
        points: [
          '负责 Nuju Coffee 与 Zozo Garden 的内容剪辑。',
          '社交媒体、照片与视频内容。',
        ],
      },
      {
        period: '2023',
        place: 'Temptation',
        role: '创意总监 · 平面设计师',
        points: [
          '创意指导与视觉设计。',
          '品牌与视觉识别开发。',
        ],
      },
    ],
  },
}

// Timeline entries must stay in the same order as the GLB camera focus anchors.
const POINT_ORDER = FOCUS_POINTS

const EASE = [0.22, 1, 0.36, 1]
const containerV = {
  hidden: {},
  show: { transition: { staggerChildren: 0.09, delayChildren: 0.04 } },
}
const itemV = {
  hidden: { opacity: 0, y: 26 },
  show: { opacity: 1, y: 0, transition: { duration: 0.75, ease: EASE } },
}

function Entry({ entry, index }: { entry: ResumeEntry; index: number }) {
  return (
    <motion.div
      className="tl-entry"
      data-point={POINT_ORDER[index]}
      variants={containerV}
      initial="hidden"
      whileInView="show"
      viewport={{ once: true, margin: '-12% 0px -12% 0px' }}
    >
      <motion.span className="tl-dot" variants={itemV} aria-hidden="true" />
      <div className="tl-body">
        <motion.div className="tl-period" variants={itemV}>
          {entry.period}
        </motion.div>
        <motion.div className="tl-head" variants={itemV}>
          <h3 className="tl-place">{entry.place}</h3>
        </motion.div>
        {entry.role && (
          <motion.div className="tl-role" variants={itemV}>
            {entry.role}
          </motion.div>
        )}
        {entry.points && (
          <motion.ul className="tl-points" variants={itemV}>
            {entry.points.map((point, i) => (
              <li key={i}>{point}</li>
            ))}
          </motion.ul>
        )}
      </div>
    </motion.div>
  )
}

export default function Resume({ lang }: { lang: 'en' | 'zh' }) {
  const data = RESUME[lang]
  return (
    <section className="resume" lang={lang === 'zh' ? 'id' : 'en'}>
      <motion.h2
        className="resume-title"
        initial={{ opacity: 0, y: 20 }}
        whileInView={{ opacity: 1, y: 0 }}
        viewport={{ once: true, margin: '-10% 0px' }}
        transition={{ duration: 0.7, ease: EASE }}
      >
        {data.title}
      </motion.h2>
      <div className="timeline">
        {data.entries.map((entry, index) => (
          <Entry key={index} entry={entry} index={index} />
        ))}
      </div>
    </section>
  )
}
