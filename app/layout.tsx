// app/layout.tsx – Root layout with providers

import type { Metadata } from 'next';
import { Inter } from 'next/font/google';
import Script from 'next/script';
import './globals.css';
import Header from '@/components/Header';
import Footer from '@/components/Footer';
import SessionProvider from '@/components/SessionProvider';
import DeploymentRefresh from '@/components/DeploymentRefresh';
import Analytics from '@/components/Analytics';
import { Toaster } from 'react-hot-toast';

const inter = Inter({
  subsets: ['latin'],
  display: 'swap',
});

const siteUrl = 'https://www.ontapjobsearch.com';
const analyticsMeasurementId = 'G-XLJL0PXJ0V';

export const metadata: Metadata = {
  metadataBase: new URL(siteUrl),
  title: 'Ontap Jobs – Specialist UK Office & Business Support Jobs',
  description: 'Find curated UK jobs in Admin & Business Support, Finance & Accounts, Legal Assistant & Paralegal and Marketing. Updated daily. Apply direct, no registration required.',
  icons: {
    icon: [
      {
        url: '/assets/ontap-icon-v2.svg',
        type: 'image/svg+xml',
      },
    ],
    shortcut: '/assets/ontap-icon-v2.svg',
    apple: '/assets/ontap-icon-v2.svg',
  },
};

const organizationStructuredData = {
  '@context': 'https://schema.org',
  '@type': 'Organization',
  '@id': `${siteUrl}/#organization`,
  name: 'Ontap Jobs',
  alternateName: 'Ontap Job Search',
  legalName: 'Ontap Learning Ltd',
  url: siteUrl,
  logo: {
    '@type': 'ImageObject',
    url: `${siteUrl}/assets/ontap-icon-v2.svg`,
  },
  email: 'john@ontapcreative.co.uk',
  contactPoint: {
    '@type': 'ContactPoint',
    contactType: 'general enquiries',
    email: 'john@ontapcreative.co.uk',
    availableLanguage: 'English',
  },
};

const websiteStructuredData = {
  '@context': 'https://schema.org',
  '@type': 'WebSite',
  '@id': `${siteUrl}/#website`,
  name: 'Ontap Jobs',
  alternateName: 'Ontap Job Search',
  url: siteUrl,
  publisher: {
    '@id': `${siteUrl}/#organization`,
  },
  inLanguage: 'en-GB',
};

function deploymentVersion() {
  return (
    process.env.VERCEL_GIT_COMMIT_SHA ||
    process.env.VERCEL_URL ||
    null
  );
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <head>
        <meta
          name="impact-site-verification"
          {...{ value: '04d049d4-d81c-4ec1-8457-5d8d8bc86487' }}
        />
        <script
          type="application/ld+json"
          dangerouslySetInnerHTML={{
            __html: JSON.stringify(organizationStructuredData),
          }}
        />
        <script
          type="application/ld+json"
          dangerouslySetInnerHTML={{
            __html: JSON.stringify(websiteStructuredData),
          }}
        />
        <Script id="ontap-ga4-bootstrap" strategy="beforeInteractive">
          {`(function () {
  var measurementId = '${analyticsMeasurementId}';
  var automationPattern = /(?:Googlebot|bingbot|Baiduspider|YandexBot|DuckDuckBot|HeadlessChrome|PhantomJS|Selenium|Playwright|Puppeteer|facebookexternalhit|Twitterbot|LinkedInBot|Discordbot|Slackbot|WhatsApp)/i;
  var currentWindow = window;
  if (automationPattern.test(currentWindow.navigator.userAgent)) {
    currentWindow.__ontapAnalyticsSuppressed = 'automation';
    return;
  }
  currentWindow.dataLayer = currentWindow.dataLayer || [];
  currentWindow.gtag = currentWindow.gtag || function () {
    currentWindow.dataLayer.push(arguments);
  };
  if (!currentWindow.__ontapAnalyticsLoaded) {
    currentWindow.__ontapAnalyticsLoaded = true;
    currentWindow.gtag('js', new Date());
    currentWindow.gtag('config', measurementId);
    var script = document.createElement('script');
    script.async = true;
    script.src = 'https://www.googletagmanager.com/gtag/js?id=' + measurementId;
    document.head.appendChild(script);
  }
})();`}
        </Script>
      </head>
      <body className={`${inter.className} antialiased flex flex-col min-h-screen`} suppressHydrationWarning>
        <Analytics />
        <Toaster position="top-right" />
        <DeploymentRefresh deploymentVersion={deploymentVersion()} />
        <SessionProvider>
          <Header />
          <main className="flex-1">{children}</main>
          <Footer />
        </SessionProvider>
      </body>
    </html>
  );
}
