import type { Metadata } from "next";
import Link from "next/link";

const url = "https://www.ontapjobsearch.com/ai-at-work/ai-and-the-future-of-office-jobs";
const title = "AI and the future of office jobs: what the latest research tells us";
const description = "New US research on AI, hiring and the value of experience, with Ontap’s UK office job advert findings and practical examples.";

export const metadata: Metadata = {
  title: "AI and the Future of Office Jobs | Ontap",
  description,
  alternates: { canonical: url },
  openGraph: { title, description, type: "article", url, publishedTime: "2026-12-22" },
};

const articleSchema = {
  "@context": "https://schema.org",
  "@type": "Article",
  headline: title,
  description,
  datePublished: "2026-12-22",
  mainEntityOfPage: url,
  author: { "@type": "Organization", name: "Ontap Job Search" },
  publisher: { "@type": "Organization", name: "Ontap Job Search" },
  inLanguage: "en-GB",
};

const breadcrumbSchema = {
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  itemListElement: [
    { "@type": "ListItem", position: 1, name: "Home", item: "https://www.ontapjobsearch.com/" },
    { "@type": "ListItem", position: 2, name: "AI at work", item: "https://www.ontapjobsearch.com/ai-at-work" },
    { "@type": "ListItem", position: 3, name: title, item: url },
  ],
};

const examples = [
  ["Entering invoice details", "Investigating accounting discrepancies"],
  ["Answering standard customer enquiries", "Resolving complex customer complaints"],
  ["Producing standard letters", "Coordinating legal cases and liaising with clients"],
  ["Compiling routine reports", "Interpreting results and recommending actions"],
  ["Writing basic marketing copy", "Planning campaigns and understanding customer behaviour"],
];

const sources = [
  ["Federal Reserve Bank of Cleveland – Job Finding and Unemployment in the Age of AI", "https://www.clevelandfed.org/publications/economic-commentary/2026/ec-202626-job-finding-and-unemployment-in-the-age-of-ai"],
  ["Raymond and Dillon (MIT and Microsoft Research) – AI-Assisted Programming and Labor Demand", "https://arxiv.org/abs/2611.31083"],
  ["US Census Bureau working paper – Graduating into Disruption", "https://www2.census.gov/library/working-papers/2026/adrm/ces/CES-WP-26-56.pdf"],
  ["Burning Glass Institute – Fewer Rungs, New Bridges", "https://www.burningglassinstitute.org/research/fewer-rungs-new-bridges"],
  ["The New York Times – 21 December 2026", "https://www.nytimes.com/2026/12/21/business/economy/ai-job-market-young-workers.html"],
];

export default function AiFutureOfficeJobsPage() {
  return (
    <div className="mx-auto max-w-4xl px-5 py-8 sm:px-6 sm:py-12">
      <nav aria-label="Breadcrumb" className="mb-7 text-sm text-slate-600">
        <Link href="/" className="hover:underline">Home</Link> › <Link href="/ai-at-work" className="hover:underline">AI at work</Link> › <span aria-current="page">AI and office jobs</span>
      </nav>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(articleSchema) }} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(breadcrumbSchema) }} />
      <article className="leading-7 text-slate-700">
        <header className="mb-7">
          <p className="mb-3 text-sm font-semibold text-blue-700">Ontap AI at Work · <time dateTime="2026-12-22">22 December 2026</time></p>
          <h1 className="text-[28px] font-bold leading-tight tracking-tight text-slate-950 sm:text-4xl">{title}</h1>
        </header>
        <p className="mb-5">Recent US studies provide growing evidence that artificial intelligence is changing the employment market. However, the findings may be more encouraging for existing office workers than some of the more alarming predictions suggest.</p>

        <h2 className="mb-3 mt-9 text-xl font-bold text-slate-950">Slower recruitment, not widespread redundancies</h2>
        <p className="mb-5">Research from the Federal Reserve Bank of Cleveland found that rising unemployment in AI-exposed occupations was largely associated with people taking longer to find jobs, rather than existing employees losing them.</p>
        <p className="mb-5">A separate study by MIT and Microsoft researchers, covering more than 5,400 multinational companies, found that among firms prompted to adopt AI coding tools by scheduled contract reviews, quarterly technical recruitment fell by 29% after one year, without an increase in employee departures. Junior technical roles were most affected.</p>
        <p className="mb-5">A September working paper by US Census Bureau researchers also estimated a five-percentage-point fall in initial employment prospects and a 13% reduction in initial earnings for graduates in the tenth of degree subjects most exposed to AI.</p>

        <h2 className="mb-3 mt-9 text-xl font-bold text-slate-950">The importance of &lsquo;messy jobs&rsquo;</h2>
        <p className="mb-5">Perhaps one of the most encouraging findings for traditional office workers is the concept of &lsquo;messy jobs&rsquo; – roles involving a varied and often unpredictable combination of responsibilities.</p>
        <p className="mb-5">An office administrator might resolve customer enquiries, coordinate colleagues, prepare documents and manage competing priorities, all within the same morning.</p>
        <p className="mb-5">While AI can automate individual tasks, replacing an entire role involving experience, judgement, adaptability and human interaction is potentially much more difficult.</p>

        <h2 className="mb-3 mt-9 text-xl font-bold text-slate-950">AI is creating opportunities too</h2>
        <p className="mb-3">Research from the Burning Glass Institute found that between 2023 and 2025, among the third of US occupations most exposed to AI:</p>
        <ul className="mb-5 list-disc space-y-2 pl-6">
          <li>Employment grew by <strong>1.4 million</strong> in occupations where AI complements human capabilities.</li>
          <li>Employment fell by <strong>820,000</strong> in occupations more susceptible to automation.</li>
        </ul>
        <p className="mb-5 text-sm italic">These are observed employment changes, not proof that AI caused every gain or loss.</p>

        <h3 className="mb-3 mt-7 text-lg font-bold text-slate-950">What does this look like in practice?</h3>
        <div className="my-6 overflow-x-auto">
          <table className="w-full table-fixed border-collapse text-left text-sm sm:text-base">
            <thead><tr className="border-b bg-blue-50 text-slate-950">
              <th scope="col" className="w-1/2 px-3 py-3 sm:px-4">Tasks more open to automation</th>
              <th scope="col" className="w-1/2 px-3 py-3 sm:px-4">Work where AI can support human expertise</th>
            </tr></thead>
            <tbody>{examples.map(([task, expertise]) => (
              <tr key={task} className="border-b border-slate-200">
                <td className="px-3 py-3 align-top sm:px-4">{task}</td>
                <td className="px-3 py-3 align-top sm:px-4">{expertise}</td>
              </tr>
            ))}</tbody>
          </table>
        </div>
        <p className="mb-5">These examples illustrate why the same occupation can contain both vulnerable and resilient elements. An accounts assistant who investigates discrepancies, communicates with suppliers and exercises judgement offers considerably more than someone performing routine data entry alone.</p>
        <p className="mb-5 font-semibold text-slate-950">It may be the individual tasks within office jobs that disappear, rather than the jobs themselves.</p>
        <p className="mb-5 text-sm italic">These are Ontap’s practical illustrations of the research, rather than specific findings from the studies.</p>

        <h2 className="mb-3 mt-9 text-xl font-bold text-slate-950">What are UK employers actually asking for?</h2>
        <p className="mb-5">Ontap’s <Link href="/ai-at-work/ai-job-advert-watch/november-2026" className="font-semibold text-blue-700 underline underline-offset-4">November 2026 analysis</Link> of 4,786 UK office job adverts found that just <strong>4%</strong> mentioned AI, rising to around <strong>20%</strong> in marketing.</p>
        <p className="mb-5">Across administration, finance and legal support, some employers were looking for practical AI experience, while others simply welcomed a willingness to learn. These figures reflect mentions in a snapshot of advertised vacancies, including recruitment and background references, rather than actual workplace adoption.</p>
        <p className="mb-5">One possibility is that job descriptions have yet to catch up with changes in the workplace. Employers may already be integrating AI into everyday processes while continuing to advertise vacancies using traditional job descriptions.</p>
        <p className="mb-5">Consequently, the relatively low proportion of adverts mentioning AI may understate its growing importance in office work. Jobseekers should not necessarily wait until employers explicitly request AI skills before developing them.</p>

        <h2 className="mb-3 mt-9 text-xl font-bold text-slate-950">The message for office workers</h2>
        <p className="mb-5">Whether you are starting your career, looking for your next job or have 20 years of office experience, developing practical AI skills alongside your existing expertise is a sensible step.</p>
        <p className="mb-5">The emerging evidence suggests that the future of office employment may be less about replacing people and more about changing how they work.</p>

        <h2 className="mb-3 mt-9 text-xl font-bold text-slate-950">Sources and further reading</h2>
        <ul className="mb-5 list-disc space-y-2 pl-6">
          {sources.map(([label, href]) => <li key={href}><a href={href} className="text-blue-700 underline underline-offset-4">{label}</a></li>)}
          <li><Link href="/ai-at-work/ai-job-advert-watch/november-2026" className="text-blue-700 underline underline-offset-4">Ontap – November AI Job Advert Watch</Link></li>
          <li><Link href="/ai-at-work" className="text-blue-700 underline underline-offset-4">Ontap – Practical AI advice for office workers</Link></li>
        </ul>
      </article>
    </div>
  );
}
