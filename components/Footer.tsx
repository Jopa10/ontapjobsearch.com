// components/Footer.tsx - Site footer component
'use client';

import Link from 'next/link';
import { usePathname } from 'next/navigation';

export default function Footer() {
    const pathname = usePathname();
    const isAdmin = pathname?.startsWith('/admin');
    const currentYear = new Date().getFullYear();

    if (isAdmin) {
        return null;
    }

    return (
        <footer className="bg-gray-900 text-gray-300 mt-auto">
            <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6 md:py-12">
                <div className="grid grid-cols-2 md:grid-cols-4 gap-5 md:gap-8">
                    {/* Company Info */}
                    <div className="col-span-2 md:col-span-2">
                        <h3 className="text-white text-lg font-bold mb-2 md:mb-4">Ontap Jobs</h3>
                        <p className="text-sm mb-0 md:mb-4">
                            Curated UK jobs by role and region, checked regularly and available without signup.
                        </p>
                    </div>

                    {/* Quick Links */}
                    <div>
                        <h4 className="text-white text-sm font-semibold mb-2 md:mb-4 uppercase tracking-wider">
                            Quick Links
                        </h4>
                        <ul className="space-y-1 md:space-y-2">
                            <li>
                                <Link prefetch={false} href="/" className="text-sm hover:text-white transition-colors">
                                    Home
                                </Link>
                            </li>
                            <li>
                                <Link prefetch={false} href="/browse-jobs" className="text-sm hover:text-white transition-colors">
                                    Browse Jobs
                                </Link>
                            </li>
                            <li>
                                <Link prefetch={false} href="/ai-at-work" className="text-sm hover:text-white transition-colors">
                                    AI at work
                                </Link>
                            </li>
                            <li>
                                <Link prefetch={false} href="/about" className="text-sm hover:text-white transition-colors">
                                    About Us
                                </Link>
                            </li>
                        </ul>
                    </div>

                    {/* Legal */}
                    <div>
                        <h4 className="text-white text-sm font-semibold mb-2 md:mb-4 uppercase tracking-wider">
                            Legal
                        </h4>
                        <ul className="space-y-1 md:space-y-2">
                            <li>
                                <Link prefetch={false} href="/privacy-policy" className="text-sm hover:text-white transition-colors">
                                    Privacy Policy
                                </Link>
                            </li>
                            <li>
                                <Link prefetch={false} href="/terms-of-service" className="text-sm hover:text-white transition-colors">
                                    Terms of Service
                                </Link>
                            </li>
                            <li>
                                <Link prefetch={false} href="/contact" className="text-sm hover:text-white transition-colors">
                                    Contact Us
                                </Link>
                            </li>
                        </ul>
                    </div>
                </div>

                {/* Copyright */}
                <div className="mt-5 pt-5 md:mt-8 md:pt-8 border-t border-gray-800 text-center">
                    <p className="text-sm">
                        © {currentYear} Ontap Jobs. All rights reserved.
                    </p>
                </div>
            </div>
        </footer>
    );
}
