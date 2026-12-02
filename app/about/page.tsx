import type { Metadata } from 'next'
import Link from 'next/link'

export const metadata: Metadata = {
  title: 'About Ontap Jobs',
  description:
    'Ontap Jobs is an independent UK job-search service specialising in Admin & Business Support, Finance & Accounts, Legal Assistant & Paralegal and Marketing. Updated daily, free to jobseekers.',
  alternates: { canonical: 'https://www.ontapjobsearch.com/about' },
}

const specialisms = [
  { label: 'Admin & Business Support', href: '/jobs/search?q=admin', description: 'administrators, receptionists, service administrators, office coordinators and business support roles.' },
  { label: 'Finance & Accounts', href: '/jobs/search?q=accounts', description: 'accounts assistants, assistant accountants, bookkeepers, credit controllers and payroll roles, generally without a requirement for professional accountancy qualifications.' },
  { label: 'Legal Assistant & Paralegal', href: '/jobs/search?q=paralegal', description: 'legal assistants, paralegals, legal secretaries and legal support roles.' },
  { label: 'Marketing', href: '/jobs/search?q=marketing', description: 'marketing assistants, executives, coordinators and related roles.' },
]

export default function AboutPage() {
  return (
    <main className="mx-auto max-w-3xl px-4 py-10 sm:px-6">
      <h1 className="mb-6 text-3xl font-semibold">About Ontap Jobs</h1>
      <div className="space-y-8 leading-7">
        <section>
          <h2 className="mb-3 text-2xl font-semibold">What is Ontap Jobs?</h2>
          <p>Ontap Jobs (the everyday name for Ontap Job Search) is an independent UK job-search service specialising in office-based and business support careers, with salaries typically between £25,000 and £42,000.</p>
          <p className="mt-3">Unlike general job boards, Ontap Jobs focuses on four core occupational areas, helping jobseekers find relevant opportunities without searching through thousands of unrelated vacancies.</p>
        </section>
        <section>
          <h2 className="mb-3 text-2xl font-semibold">Which jobs does Ontap Jobs specialise in?</h2>
          <p>We focus on four core occupational areas:</p>
          <ul className="my-3 list-disc space-y-2 pl-6">
            {specialisms.map(({ label, href, description }) => (
              <li key={label}>
                <Link href={href} className="font-semibold text-blue-700 underline hover:no-underline">{label}</Link>
                {' – '}{description}
              </li>
            ))}
          </ul>
          <p>Both full-time and part-time opportunities are included.</p>
        </section>
        <section>
          <h2 className="mb-3 text-2xl font-semibold">Where does Ontap Jobs operate?</h2>
          <p>Ontap Jobs focuses exclusively on the UK employment market.</p>
          <p className="mt-3">Vacancies are organised by occupation, region, town and city, making it easier for jobseekers to find relevant opportunities in their preferred locations. <Link href="/browse-jobs" className="text-blue-700 underline hover:no-underline">Browse current job pages</Link>.</p>
        </section>
        <section>
          <h2 className="mb-3 text-2xl font-semibold">Where do our vacancies come from?</h2>
          <p>Vacancies are sourced from established recruitment networks, employers, recruitment agencies and public-sector vacancy providers.</p>
          <p className="mt-3">Ontap Jobs applies its own selection criteria, taking account of job responsibilities, salary, qualifications and location.</p>
        </section>
        <section>
          <h2 className="mb-3 text-2xl font-semibold">How frequently are vacancies updated?</h2>
          <p>Job listings are updated daily.</p>
          <p className="mt-3">Vacancies are checked against the latest available supplier information, with duplicate, unsuitable and no-longer-current listings removed from our published selection.</p>
        </section>
        <section>
          <h2 className="mb-3 text-2xl font-semibold">Is Ontap Jobs free to use?</h2>
          <p>Yes. Ontap Jobs is completely free for jobseekers. There is no charge to search, view vacancies or follow application links.</p>
        </section>
        <section>
          <h2 className="mb-3 text-2xl font-semibold">Do I need to register?</h2>
          <p>No. Jobseekers can browse vacancies and follow application links without creating an account or registering their personal details.</p>
          {/* Add the approved optional email alerts paragraph once alerts are publicly available. */}
        </section>
        <section>
          <h2 className="mb-3 text-2xl font-semibold">How do I apply for a job?</h2>
          <p className="font-semibold">Two clicks to apply. No registration required.</p>
          <p className="mt-3">Ontap Jobs is designed to get you from finding a vacancy to its external application page in no more than two clicks.</p>
          <p className="mt-3">We avoid unnecessary registration, intermediate pages and application barriers.</p>
          <p className="mt-3">Each vacancy directs jobseekers to the employer, recruitment agency or original vacancy provider. Ontap Jobs does not process applications or make recruitment decisions.</p>
        </section>
        <section>
          <h2 className="mb-3 text-2xl font-semibold">How is Ontap Jobs funded?</h2>
          <p>Ontap Jobs is privately owned and commercially funded. We receive revenue from some vacancy providers for referring jobseekers to their advertised opportunities.</p>
          <p className="mt-3">The service remains free to jobseekers.</p>
        </section>
        <section>
          <h2 className="mb-3 text-2xl font-semibold">Who operates Ontap Jobs?</h2>
          <p>Ontap Jobs is owned and operated by Ontap Learning Ltd, a UK-registered company.</p>
          <dl className="my-3">
            <div><dt className="inline font-semibold">Registered company: </dt><dd className="inline">Ontap Learning Ltd</dd></div>
            <div><dt className="inline font-semibold">Company number: </dt><dd className="inline">15996381</dd></div>
            <div><dt className="inline font-semibold">Incorporated: </dt><dd className="inline">3 October 2024</dd></div>
            <div><dt className="inline font-semibold">Website: </dt><dd className="inline"><Link href="/" className="text-blue-700 underline hover:no-underline">www.ontapjobsearch.com</Link></dd></div>
          </dl>
          <p>For general enquiries, please visit our <Link href="/contact" className="text-blue-700 underline hover:no-underline">Contact page</Link>.</p>
        </section>
      </div>
    </main>
  )
}
