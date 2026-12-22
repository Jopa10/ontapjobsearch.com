import type { Metadata } from "next";
import Link from "next/link";

const canonicalUrl = "https://www.ontapjobsearch.com/ai-at-work";

export const metadata: Metadata = {
  title: "AI at Work: Practical Tips and Course Reviews | Ontap",
  description: "Practical AI help for everyday office work: advice by job type, example prompts, first-hand course reviews and reports on AI in job adverts.",
  alternates: { canonical: canonicalUrl },
};

const breadcrumbSchema = {
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  itemListElement: [
    { "@type": "ListItem", position: 1, name: "Home", item: "https://www.ontapjobsearch.com/" },
    { "@type": "ListItem", position: 2, name: "AI at work", item: canonicalUrl },
  ],
};

export default function AiAtWorkPage() {
  return (
    <div className="mx-auto max-w-4xl px-5 py-8 sm:px-6 sm:py-12">
      <nav aria-label="Breadcrumb" className="mb-7 text-sm text-slate-600">
        <ol className="flex flex-wrap items-center gap-2">
          <li><Link href="/" className="underline-offset-4 hover:underline">Home</Link></li>
          <li aria-hidden="true">&gt;</li>
          <li aria-current="page" className="font-medium text-slate-900">AI at work</li>
        </ol>
      </nav>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(breadcrumbSchema) }} />
      <header className="mb-8">
        <p className="mb-3 text-sm font-bold uppercase tracking-wider text-blue-700">Ontap AI at work</p>
        <h1 className="mb-4 text-3xl font-extrabold tracking-tight text-slate-950 sm:text-4xl">Practical AI help for everyday office work</h1>
        <p className="max-w-2xl text-lg leading-8 text-slate-700">
          Useful tips and honest course reviews to help you use AI with confidence—in your current job or your next one.
        </p>
      </header>

      <section aria-labelledby="ai-future-office-jobs" className="mb-8 rounded-2xl border border-blue-100 bg-blue-50 p-6">
        <p className="mb-2 text-sm font-semibold text-blue-700">Research and insights · 22 December 2026</p>
        <h2 id="ai-future-office-jobs" className="mb-3 text-2xl font-bold text-slate-950">AI and the future of office jobs</h2>
        <p className="mb-4 max-w-3xl leading-7 text-slate-700">What recent US studies and Ontap’s UK advert research tell us about recruitment, office experience and the kinds of work AI can support.</p>
        <Link href="/ai-at-work/ai-and-the-future-of-office-jobs" className="font-bold text-blue-700 underline underline-offset-4 hover:text-blue-900">Read the article →</Link>
      </section>

      <div className="grid gap-5 sm:grid-cols-2">
        <article className="flex flex-col overflow-hidden rounded-2xl border border-blue-100 bg-white shadow-sm">
          <p className="bg-blue-50 px-6 py-4 text-sm font-bold uppercase tracking-wider text-blue-700">Practical help</p>
          <div className="flex flex-1 flex-col p-6">
            <h2 className="mb-3 text-2xl font-bold text-slate-950">Start with a task you already do</h2>
            <p className="mb-4 leading-7 text-slate-700">Four straightforward ways to try AI, with example prompts you can adapt.</p>
            <ul className="mb-6 list-disc space-y-2 pl-5 text-slate-700">
              <li>Turn meeting notes into actions</li>
              <li>Draft a clearer email</li>
              <li>Simplify a document</li>
              <li>Improve a customer reply</li>
            </ul>
            <Link href="/ai-tips" className="mt-auto font-bold text-blue-700 underline underline-offset-4 hover:text-blue-900">Read the AI tips →</Link>
          </div>
        </article>
        <article className="flex flex-col overflow-hidden rounded-2xl border border-blue-100 bg-white shadow-sm">
          <p className="bg-blue-50 px-6 py-4 text-sm font-bold uppercase tracking-wider text-blue-700">First-hand reviews</p>
          <div className="flex flex-1 flex-col p-6">
            <h2 className="mb-3 text-2xl font-bold text-slate-950">Which AI courses are useful for work?</h2>
            <p className="mb-4 leading-7 text-slate-700">What the courses teach, how practical they feel and who will get the most from them.</p>
            <ul className="mb-6 list-disc space-y-2 pl-5 text-slate-700">
              <li>Elements of AI</li>
              <li>OpenAI Academy: AI Foundations</li>
            </ul>
            <Link href="/ai-course-reviews" className="mt-auto font-bold text-blue-700 underline underline-offset-4 hover:text-blue-900">Read the course reviews →</Link>
          </div>
        </article>
      </div>

      <section aria-labelledby="ai-advice-by-job-type" className="mt-10 overflow-hidden rounded-3xl border border-slate-800 bg-gradient-to-br from-slate-950 via-slate-900 to-blue-950 px-5 py-7 shadow-lg sm:px-8 sm:py-9">
        <header className="mb-7 max-w-2xl">
          <p className="mb-3 text-sm font-bold uppercase tracking-wider text-blue-300">Practical help for your role</p>
          <h2 id="ai-advice-by-job-type" className="mb-3 text-2xl font-bold tracking-tight text-white sm:text-3xl">AI advice by job type</h2>
          <p className="leading-7 text-slate-300">Straightforward ways to use AI in the work you already do, with the checks and safeguards that matter.</p>
        </header>

        <div className="grid gap-4 md:grid-cols-2">
          <article className="group flex flex-col rounded-2xl bg-white p-6 shadow-sm ring-1 ring-white/10 transition duration-200 hover:-translate-y-0.5 hover:shadow-xl">
            <div className="mb-5 flex items-center justify-between gap-4">
              <span className="inline-flex h-11 w-11 items-center justify-center rounded-xl bg-blue-100 text-sm font-extrabold text-blue-800">01</span>
              <span className="rounded-full bg-emerald-100 px-3 py-1 text-xs font-bold uppercase tracking-wider text-emerald-800">New</span>
            </div>
            <p className="mb-2 text-sm font-bold uppercase tracking-wider text-blue-700">Reception and office admin</p>
            <h3 className="mb-3 text-xl font-bold leading-snug text-slate-950">Your front desk, with AI</h3>
            <p className="mb-6 leading-7 text-slate-700">Four useful tasks to try this week, from clearer emails to meeting actions, plus two important cautions.</p>
            <Link href="/ai-at-work/reception-and-office-admin" className="mt-auto inline-flex items-center font-bold text-blue-700 underline underline-offset-4 group-hover:text-blue-900">Read the practical guide →</Link>
          </article>

          <article className="group flex flex-col rounded-2xl border border-white/15 bg-white/10 p-6 backdrop-blur-sm transition duration-200 hover:-translate-y-0.5 hover:bg-white/15">
            <div className="mb-5 flex items-center justify-between gap-4">
              <span className="inline-flex h-11 w-11 items-center justify-center rounded-xl bg-white/10 text-sm font-extrabold text-white ring-1 ring-white/20">02</span>
              <span className="rounded-full bg-emerald-200/15 px-3 py-1 text-xs font-bold uppercase tracking-wider text-emerald-100 ring-1 ring-emerald-100/20">New</span>
            </div>
            <p className="mb-2 text-sm font-bold uppercase tracking-wider text-blue-200">Accounts and finance admin</p>
            <h3 className="mb-3 text-xl font-bold leading-snug text-white">AI is doing the data entry. Checking is your skill.</h3>
            <p className="mb-6 leading-7 text-slate-300">How accounts assistants can use AI to draft and explain while keeping control of every figure.</p>
            <Link href="/ai-at-work/accounts-and-finance-admin" className="mt-auto inline-flex items-center font-bold text-blue-200 underline underline-offset-4 group-hover:text-white">Read the practical guide →</Link>
          </article>
        </div>
      </section>

      <section aria-labelledby="ai-job-advert-watch" className="mt-8 border-b border-slate-200 py-6">
        <p className="mb-3 text-sm font-semibold text-blue-700">AI Job Advert Watch · November 2026</p>
        <h2 id="ai-job-advert-watch" className="mb-3 text-2xl font-bold text-slate-950">AI in office jobs: what has changed since October?</h2>
        <p className="mb-5 max-w-3xl leading-7 text-slate-700">Six weeks on, around 4% of nearly 4,800 office-family adverts mentioned AI. See practical examples from admin, finance, legal support and marketing.</p>
        <Link href="/ai-at-work/ai-job-advert-watch/november-2026" className="font-bold text-blue-700 underline underline-offset-4 hover:text-blue-900">Read the November report →</Link> <Link href="/ai-at-work/ai-job-advert-watch" className="ml-4 font-semibold text-blue-700 underline underline-offset-4">All reports</Link>
      </section>

      <aside className="mt-6 flex flex-wrap items-center justify-between gap-4">
        <p className="text-slate-700">Looking for your next office role?</p>
        <Link href="/browse-jobs" className="font-bold text-blue-700 underline underline-offset-4 hover:text-blue-900">Browse current jobs →</Link>
      </aside>
    </div>
  );
}
