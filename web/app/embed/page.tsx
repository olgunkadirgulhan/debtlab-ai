import type { Metadata } from "next";
import { PageIntro } from "@/components/Blocks";
import { SITE_URL } from "@/lib/site";

const HREF = "/embed/";
const SNIPPET = `<iframe src="${SITE_URL}/widget/credit-card-payoff.html" title="Credit card payoff calculator" width="100%" height="360" style="border:0;max-width:540px" loading="lazy"></iframe>
<p style="font-size:12px">Calculator by <a href="${SITE_URL}/calculators/credit-card-payoff/">DebtLab credit card payoff calculator</a></p>`;

export const metadata: Metadata = {
  title: "Free Credit Card Payoff Calculator Widget for Your Website",
  description:
    "Add a free credit card payoff calculator to your blog or website. Copy one line of code. No signup, no ads, no tracking, mobile friendly.",
  alternates: { canonical: HREF },
};

export default function Page() {
  return (
    <div className="mx-auto max-w-4xl px-4 pt-8">
      <PageIntro eyebrow="For bloggers, coaches and credit unions" title="Free Credit Card Payoff Calculator Widget">
        Give your readers a quick way to see how long their card balance will take to pay off and what it costs in interest.
        Paste the code below into any page. Free, no signup, no ads inside the widget, no cookies.
      </PageIntro>
      <h2 className="mb-3 text-xl font-bold">Preview</h2>
      <iframe src="/widget/credit-card-payoff.html" title="Credit card payoff calculator preview" width="100%" height="360" style={{ border: 0, maxWidth: 540 }} loading="lazy" />
      <h2 className="mb-3 mt-10 text-xl font-bold">Embed code</h2>
      <p className="mb-3 text-muted">Copy and paste this HTML where you want the calculator to appear (WordPress: use a Custom HTML block).</p>
      <pre className="overflow-x-auto rounded-xl border border-line bg-brand-soft p-4 text-xs"><code>{SNIPPET}</code></pre>
      <div className="prose mt-10 max-w-none">
        <h2>What the widget does</h2>
        <ul>
          <li>Takes a balance, APR and fixed monthly payment.</li>
          <li>Shows months to payoff and total interest, using a monthly rate of APR ÷ 12.</li>
          <li>Warns when the payment does not cover the monthly interest.</li>
          <li>Shows how much an extra $50 a month would save.</li>
        </ul>
        <h2>Terms</h2>
        <p>
          The widget is free for any site. Please keep the short credit line under it. Results are estimates for education, not
          financial advice. Questions or want a different calculator (snowball, avalanche, debt-to-income)? Use the contact page.
        </p>
      </div>
    </div>
  );
}
