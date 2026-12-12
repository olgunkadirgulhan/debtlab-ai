import type { Metadata } from "next";
import Link from "next/link";
import { PageIntro } from "@/components/Blocks";
import { OPERATOR } from "@/lib/site";

export const metadata: Metadata = {
  title: "How Our Calculators Work: Methodology and Sources",
  description:
    "The exact math behind DebtLab's debt payoff calculators: monthly interest, snowball and avalanche order, limits, and the public sources we check our numbers against.",
  alternates: { canonical: "/methodology/" },
};

export default function Page() {
  return (
    <div className="mx-auto max-w-4xl px-4 pt-10">
      <PageIntro eyebrow="Methodology" title="How our numbers are calculated">
        Every result on DebtLab comes from the same small set of formulas. Here they are, with their limits and our sources.
      </PageIntro>
      <div className="prose card p-6 sm:p-8">
        <h2>1. Monthly interest</h2>
        <p>
          We turn the APR into a monthly rate: <strong>monthly rate = APR ÷ 12</strong>. Each month, interest = balance × monthly rate.
          The interest is added to the balance and your payment is subtracted. We repeat this month by month until the balance reaches
          zero. The total interest is the sum of every month&apos;s interest.
        </p>
        <p>
          Example: $5,000 at 24% APR is 2% a month, so the first month&apos;s interest is $100. A $150 payment lowers the balance by only
          $50 in that month.
        </p>
        <h2>2. When a payment is too small</h2>
        <p>
          If a payment is equal to or smaller than the first month&apos;s interest, the balance never goes down. Our calculators then
          show that the debt cannot be paid off at that payment instead of showing a date. We also stop at 600 months (50 years).
        </p>
        <h2>3. Snowball and avalanche</h2>
        <ul>
          <li><strong>Snowball:</strong> debts are ordered from the smallest balance to the largest.</li>
          <li><strong>Avalanche:</strong> debts are ordered from the highest APR to the lowest.</li>
        </ul>
        <p>
          Each month every debt receives its minimum payment. Whatever is left of your monthly budget goes to the first debt in the order.
          When a debt is paid off, its payment rolls over to the next one. This is how the payoff order and the debt-free date are found.
        </p>
        <h2>4. Credit score simulator</h2>
        <p>
          The score simulator is an educational estimate, not a real credit score. It weighs your answers roughly like the five factor
          groups FICO publishes (payment history, amounts owed, length of credit history, new credit and credit mix) and maps them to the
          300–850 range. Only the credit bureaus and lenders can give you your actual score.
        </p>
        <h2>What our numbers do not include</h2>
        <ul>
          <li>Most card issuers calculate interest on the average daily balance, so real statements can differ by a few dollars a month.</li>
          <li>Fees (late, annual, balance transfer fees unless you enter them) and penalty APRs.</li>
          <li>Changes to your APR over time, such as a promotional rate ending or a variable rate moving with the prime rate.</li>
          <li>New purchases on the card while you pay it down.</li>
        </ul>
        <h2>Sources we check against</h2>
        <ul>
          <li>
            Consumer Financial Protection Bureau (CFPB): explanations of APR, minimum payments and credit card statements,{" "}
            <a href="https://www.consumerfinance.gov/consumer-tools/credit-cards/" rel="noopener">consumerfinance.gov</a>.
          </li>
          <li>
            Federal Reserve G.19 Consumer Credit release, for the average interest rate on credit card accounts we use in examples,{" "}
            <a href="https://www.federalreserve.gov/releases/g19/current/" rel="noopener">federalreserve.gov</a>.
          </li>
          <li>
            myFICO, for the factor groups behind FICO scores,{" "}
            <a href="https://www.myfico.com/credit-education/whats-in-your-credit-score" rel="noopener">myfico.com</a>.
          </li>
        </ul>
        <h2>Editorial policy</h2>
        <ul>
          <li>Every figure in our articles and videos is produced by these formulas, not estimated by hand.</li>
          <li>The calculators run in your browser; we do not see or store the numbers you enter.</li>
          <li>We do not promise results. Affiliate links, if any, are labeled and never change a calculation.</li>
          <li>Found a mistake? <Link href="/contact/">Tell us</Link> and we will fix it and update the page.</li>
        </ul>
        <p className="text-sm text-muted">
          DebtLab is operated by {OPERATOR}. It provides educational information only and is not a financial advisor. See the{" "}
          <Link href="/disclaimer/">disclaimer</Link>.
        </p>
      </div>
    </div>
  );
}
