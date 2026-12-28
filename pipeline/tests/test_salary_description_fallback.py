import unittest

import pandas as pd

from scripts import service_admin_pipeline_core as core


class SalaryDescriptionFallbackTests(unittest.TestCase):
    def test_standalone_up_to_without_currency_is_annual_salary(self):
        self.assertEqual(
            core.extract_salary_from_description("Permanent role\n\nUp to 28,000\n\nBased in Bristol"),
            "Up to £28,000 per year",
        )

    def test_salary_label_without_currency_is_annual_salary(self):
        self.assertEqual(
            core.extract_salary_from_description("Salary: 32,500"),
            "£32,500 per year",
        )

    def test_non_salary_large_number_is_not_misread(self):
        self.assertEqual(
            core.extract_salary_from_description("We support up to 28,000 customers each year."),
            "",
        )

    def test_small_up_to_number_is_not_misread_as_annual_salary(self):
        self.assertEqual(core.extract_salary_from_description("Up to 500"), "")

    def test_currencyless_ph_hourly_rate_is_recovered(self):
        self.assertEqual(
            core.extract_salary_from_description("<p>Based LS15</p><p>12.71ph</p>"),
            "£12.71 per hour",
        )

    def test_currencyless_p_h_is_not_interpreted_as_pounds(self):
        self.assertEqual(
            core.extract_salary_from_description("Rate: 12.71 p/h"),
            "",
        )

    def test_acidity_ph_is_not_misread_as_salary(self):
        self.assertEqual(
            core.extract_salary_from_description("Maintain 12.71 pH in the process."),
            "",
        )

    def test_structured_salary_still_takes_precedence_over_description(self):
        row = pd.Series({
            core.COL["salary_min"]: "28000",
            core.COL["salary_max"]: "",
            core.COL["salary_period"]: "Annual",
            core.COL["salary_additional"]: "",
            core.COL["description"]: "12.71ph",
        })
        salary_text, source = core.build_salary_details(row)
        self.assertEqual(source, "structured")
        self.assertNotIn("12.71", salary_text)

    def test_existing_explicit_currency_period_fallback_still_works(self):
        self.assertEqual(
            core.extract_salary_from_description("Pay is £14.50 per hour plus benefits"),
            "£14.50 per hour",
        )

    def test_annual_salary_is_not_misread_as_hourly_rate(self):
        self.assertEqual(
            core.extract_salary_from_description(
                "Salary: £13,928.53 Hourly rate: £13.35 per hour rising to £13.66 per hour"
            ),
            "£13.35 per hour rising to £13.66 per hour",
        )

    def test_currency_salary_upper_and_lower_bounds_are_preserved(self):
        for description, expected in (
            ("Salary: Up to £25,400", "Up to £25,400 per year"),
            ("An annual salary of up to £28k (depending on experience)", "Up to £28,000 per year"),
            ("Salary: starting from £30,000, depending on experience", "From £30,000 per year"),
            ("Pay from £14.50 per hour", "From £14.50 per hour"),
        ):
            with self.subTest(description=description):
                self.assertEqual(core.extract_salary_from_description(description), expected)

    def test_explicit_range_is_preserved_even_with_a_later_cap(self):
        self.assertEqual(core.extract_salary_from_description(
            "Salary: £27,000 - £35,000 DOE\nSalary up to £35,000"), "£27,000 - £35,000 per year")

    def test_salary_range_with_missing_separator_or_terminal_punctuation(self):
        self.assertEqual(core.extract_salary_from_description(
            "Salary: £28,000 £32,000 depending on experience"), "£28,000 - £32,000 per year")
        self.assertEqual(core.extract_salary_from_description(
            "Salary: £28,000 to £32,000, depending on experience."), "£28,000 - £32,000 per year")

    def test_adjacent_money_without_salary_label_is_not_inferred_as_range(self):
        self.assertEqual(core.extract_salary_from_description("Budget £28,000 £32,000"), "")

    def test_matching_structured_single_amount_retains_advertised_bound(self):
        row = pd.Series({
            core.COL["salary_min"]: "35000",
            core.COL["salary_max"]: "",
            core.COL["salary_period"]: "Annual",
            core.COL["description"]: "Salary: up to £35,000, depending on experience.",
        })
        self.assertEqual(core.build_salary_details(row), ("Up to £35000 per year", "structured"))
        row[core.COL["salary_max"]] = "40000"
        self.assertEqual(core.build_salary_details(row), ("£35000 - £40000 per year", "structured"))


if __name__ == "__main__":
    unittest.main()
