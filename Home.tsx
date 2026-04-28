import { useEffect, useRef } from "react";

// Image paths from manus-storage
const images = {
  beforeAfter: "/manus-storage/before_after_07cb9430.png",
  journeyMap: "/manus-storage/journey_map_1597e228.png",
  problemStatements: "/manus-storage/problem_statements_75e5f9d4.png",
  eligibilityEntry: "/manus-storage/eligibility_entry_points_7ed37989.png",
  roasEntry: "/manus-storage/roas_entry_point_d191ac94.png",
  lifecycle: "/manus-storage/lifecycle_6e09e780.png",
  lifecycleAnimation: "/manus-storage/lifecycle_animation_d1d7621f.gif",
  diagnostics: "/manus-storage/diagnostics_bca36df8.png",
  diagnosticCard: "/manus-storage/diagnostic_card_1595ffba.png",
  sendToDeveloper: "/manus-storage/send_to_developer_1c433f5e.png",
  architecture: "/manus-storage/architecture_97a98b10.png",
  pipeline: "/manus-storage/pipeline_b51d795f.png",
};

function FadeIn({ children, className = "" }: { children: React.ReactNode; className?: string }) {
  const ref = useRef<HTMLDivElement>(null);

  useEffect(() => {
    const el = ref.current;
    if (!el) return;
    const observer = new IntersectionObserver(
      ([entry]) => {
        if (entry.isIntersecting) {
          el.classList.add("opacity-100", "translate-y-0");
          el.classList.remove("opacity-0", "translate-y-5");
          observer.unobserve(el);
        }
      },
      { threshold: 0.1, rootMargin: "0px 0px -40px 0px" }
    );
    observer.observe(el);
    return () => observer.disconnect();
  }, []);

  return (
    <div ref={ref} className={`opacity-0 translate-y-5 transition-all duration-700 ease-out ${className}`}>
      {children}
    </div>
  );
}

function Figure({ src, alt, caption }: { src: string; alt: string; caption: string }) {
  return (
    <FadeIn className="my-12 max-w-[1040px] mx-auto px-6 sm:px-8">
      <img
        loading="lazy"
        src={src}
        alt={alt}
        className="w-full h-auto rounded-lg shadow-[0_4px_24px_rgba(0,0,0,0.06)]"
      />
      <p className="mt-3 text-center text-sm text-[oklch(0.55_0.02_250)] italic font-[var(--font-sans)]">
        {caption}
      </p>
    </FadeIn>
  );
}

function SectionLabel({ children }: { children: React.ReactNode }) {
  return (
    <p className="font-[var(--font-sans)] text-xs font-bold uppercase tracking-[0.14em] text-[oklch(0.65_0.15_30)] mb-2">
      {children}
    </p>
  );
}

export default function Home() {
  return (
    <div className="min-h-screen">
      {/* Hero */}
      <header className="pt-20 pb-12 sm:pt-28 sm:pb-16 text-center border-b border-border">
        <div className="max-w-[720px] mx-auto px-6">
          <p className="font-[var(--font-sans)] text-xs font-bold uppercase tracking-[0.14em] text-[oklch(0.65_0.15_30)] mb-4">
            UX Case Study
          </p>
          <h1 className="font-[var(--font-display)] text-4xl sm:text-5xl lg:text-[3.2rem] font-800 leading-[1.15] text-[oklch(0.22_0.03_250)] mb-4">
            Redesigning the pLTV Onboarding Experience: From 80 Days to Self-Serve
          </h1>
          <p className="font-[var(--font-sans)] text-base text-[oklch(0.5_0.02_250)]">
            Casey Fluster, Product Designer, Signals Value CoE
          </p>
        </div>
      </header>

      {/* The Challenge */}
      <section className="py-16 border-b border-border">
        <div className="max-w-[720px] mx-auto px-6">
          <SectionLabel>The Challenge</SectionLabel>
          <h2 className="font-[var(--font-sans)] text-2xl sm:text-3xl font-700 text-[oklch(0.22_0.03_250)] mb-6 leading-tight">
            An 80-Day Maze That Shouldn't Exist
          </h2>
          <p className="mb-5">
            When I first looked at how advertisers were integrating predictive Lifetime Value (pLTV) data into Meta's ad systems, I found a process that was fundamentally broken. The average integration took <strong className="text-[oklch(0.22_0.03_250)] font-semibold">80 days</strong> (median 59 days for direct advertisers, 41 for partners). Every step required manual intervention from a Business Engineer. Advertisers had zero visibility into their progress, and when things broke, the diagnostics were generic and unhelpful.
          </p>
          <div className="border-l-[3px] border-[oklch(0.65_0.15_30)] bg-[oklch(0.65_0.15_30_/_0.04)] pl-5 py-4 pr-4 rounded-r-md my-6">
            <p className="m-0 text-[0.95rem]">
              <strong className="text-[oklch(0.22_0.03_250)]">My goal for H1 2026:</strong> Transform this 80-day maze into a fully self-serve, transparent onboarding experience.
            </p>
          </div>
        </div>
        <Figure
          src={images.beforeAfter}
          alt="Before and after transformation"
          caption="The old process was a tangled web of manual handoffs and generic errors. The new experience is a clean, automated, step-by-step journey."
        />
      </section>

      {/* My Role */}
      <section className="py-16 border-b border-border">
        <div className="max-w-[720px] mx-auto px-6">
          <SectionLabel>My Role</SectionLabel>
          <h2 className="font-[var(--font-sans)] text-2xl sm:text-3xl font-700 text-[oklch(0.22_0.03_250)] mb-6 leading-tight">
            Sole Product Designer, Full Ownership
          </h2>
          <p className="mb-5">
            I was the <strong className="text-[oklch(0.22_0.03_250)] font-semibold">sole Product Designer</strong> on this project, embedded within a cross-functional team of 6 (1 Engineering Manager, 1 PM, 2 Software Engineers, 1 BE Tech Lead, and myself). My ownership spanned the full design lifecycle:
          </p>
          <ul className="list-none p-0 my-6 space-y-3">
            {[
              ["Foundational Research", "I authored 4 core project documents that became the team's source of truth: the advertiser onboarding journey map, the system architecture reference, the integration challenges catalog, and the diagnostic mapping framework."],
              ["End-to-End UX Design", "I designed every screen and flow in Figma across Events Manager and Ads Manager, covering eligibility checks, lifecycle tracking, diagnostics, and developer handoff. My Figma file was designated the team's source of truth for the UI."],
              ["Content Design", "I wrote all onboarding strings, diagnostic card copy, and integration guide content, collaborating with James Hawkins on technical wording for specific diagnostics like AppendValue Data Freshness."],
              ["Cross-Functional Leadership", "I led design reviews with Engineering, PM, Business Engineering, and UX Research, and actively shaped product direction by challenging decisions I believed were premature."],
              ["Launch Support", "I was part of the War Room team supporting the April 16, 2026 alpha launch to the first 5 advertisers."],
            ].map(([title, desc]) => (
              <li key={title} className="pl-5 border-l-2 border-border">
                <strong className="text-[oklch(0.22_0.03_250)] font-semibold">{title}</strong> — {desc}
              </li>
            ))}
          </ul>
        </div>
      </section>

      {/* Research */}
      <section className="py-16 border-b border-border">
        <div className="max-w-[720px] mx-auto px-6">
          <SectionLabel>Research</SectionLabel>
          <h2 className="font-[var(--font-sans)] text-2xl sm:text-3xl font-700 text-[oklch(0.22_0.03_250)] mb-6 leading-tight">
            Understanding the 80-Day Maze
          </h2>
          <p className="mb-5">
            Before designing anything, I spent November and December 2025 deeply mapping the problem space. My approach:
          </p>
          <ol className="list-none p-0 my-6 space-y-6 counter-reset-[step]">
            {[
              ["Map the end-to-end journey.", "I documented the complete advertiser onboarding process across all 5 phases — Eligibility, Integration, Validation, Campaign Setup, and Optimization — capturing every touchpoint, handoff, and decision point. This became the pLTV Advertiser Onboarding Journey document that the team referenced throughout the project."],
              ["Catalog every pain point.", "I systematically identified and categorized 49 distinct integration challenges across the journey, working with Business Engineers to understand which issues they were manually resolving most frequently. I organized these into 8 core problem statements that became the project's P0 scope."],
              ["Understand the technical architecture.", "I authored a detailed reference document on the AppendValue system architecture and data flow, tracing how pLTV data moves from advertiser purchase events through CAPI, the processing pipeline, A2A attribution, and into downstream systems."],
              ["Align with existing research.", "I mapped my findings against UXR studies published in August 2025 that had identified key challenges advertisers face during independent onboarding."],
            ].map(([title, desc], i) => (
              <li key={i} className="pl-10 relative">
                <span className="absolute left-0 top-0.5 w-7 h-7 rounded-full bg-[oklch(0.22_0.03_250)] text-white text-xs font-[var(--font-sans)] font-bold flex items-center justify-center">
                  {i + 1}
                </span>
                <strong className="text-[oklch(0.22_0.03_250)] font-semibold">{title}</strong> {desc}
              </li>
            ))}
          </ol>
        </div>
        <Figure
          src={images.journeyMap}
          alt="pLTV Implementation Journey - 5 phases, 37 steps"
          caption="The 5-phase, 37-step journey map I documented, revealing the true complexity of the 80-day integration process."
        />
        <Figure
          src={images.problemStatements}
          alt="8 core problem statements"
          caption="The 8 core problem statements I defined from the 49 challenges, which became the project's P0 scope."
        />
      </section>

      {/* Design Decisions */}
      <section className="py-16 border-b border-border">
        <div className="max-w-[720px] mx-auto px-6">
          <SectionLabel>Design Decisions</SectionLabel>
          <h2 className="font-[var(--font-sans)] text-2xl sm:text-3xl font-700 text-[oklch(0.22_0.03_250)] mb-6 leading-tight">
            Design Decisions and Rationale
          </h2>

          {/* Decision 1 */}
          <div className="pt-8 first:pt-0">
            <h3 className="font-[var(--font-sans)] text-xl font-600 text-[oklch(0.22_0.03_250)] mb-3">
              Decision 1: Three Entry Points, Not One
            </h3>
            <p className="mb-4">
              I introduced pLTV onboarding at three natural touchpoints where advertisers are already thinking about value optimization:
            </p>
            <ol className="list-none p-0 my-4 space-y-3">
              {[
                ["Dataset Overview", "where they monitor their data sources"],
                ["ROAS Tab", "where they're actively looking at return on ad spend"],
                ["L2 Ad Creation", "where they encounter the disabled pLTV option and wonder how to enable it"],
              ].map(([title, desc], i) => (
                <li key={i} className="pl-10 relative">
                  <span className="absolute left-0 top-0.5 w-7 h-7 rounded-full bg-[oklch(0.22_0.03_250)] text-white text-xs font-[var(--font-sans)] font-bold flex items-center justify-center">
                    {i + 1}
                  </span>
                  <strong className="text-[oklch(0.22_0.03_250)] font-semibold">{title}</strong> — {desc}
                </li>
              ))}
            </ol>
            <div className="bg-[oklch(0.97_0.001_250)] p-4 rounded-md mt-4">
              <p className="m-0 text-[0.95rem]">
                <strong className="text-[oklch(0.65_0.15_30)]">Why:</strong> My research showed that advertisers discover pLTV at different stages of their workflow. A single entry point would miss the majority of potential adopters. By meeting advertisers where they already are, I reduced the friction of even <em>starting</em> the integration.
              </p>
            </div>
          </div>
        </div>

        <Figure
          src={images.eligibilityEntry}
          alt="Eligibility check at point of entry"
          caption="The eligibility check I designed, showing integration readiness status at the point of entry."
        />
        <Figure
          src={images.roasEntry}
          alt="ROAS optimizations column entry point"
          caption="The new ROAS optimizations column I created — one of the three natural entry points into the pLTV onboarding flow."
        />

        <div className="max-w-[720px] mx-auto px-6">
          {/* Decision 2 */}
          <div className="pt-10 border-t border-dashed border-border mt-10">
            <h3 className="font-[var(--font-sans)] text-xl font-600 text-[oklch(0.22_0.03_250)] mb-3">
              Decision 2: Eligibility Before Integration, Not After
            </h3>
            <p className="mb-4">
              Previously, advertisers would spend weeks integrating only to discover they didn't meet minimum requirements (e.g., fewer than 100 attributed acquisition events per week). I moved eligibility checks to the <strong className="text-[oklch(0.22_0.03_250)] font-semibold">very beginning</strong> of the flow.
            </p>
            <div className="bg-[oklch(0.97_0.001_250)] p-4 rounded-md">
              <p className="m-0 text-[0.95rem]">
                <strong className="text-[oklch(0.65_0.15_30)]">Why:</strong> In the Dec 10 design review, I presented the concept of pre-flight eligibility checks. Roxane Momeni (ATX) clarified that these should focus on ensuring accuracy of 7 specific checks rather than broad screening. Daniel Krzywicki then pushed back on the ordering in the Dec 11 review, suggesting we start with technical setup before validation. I synthesized both perspectives: the final design shows eligibility requirements upfront, then guides through technical setup, with validation happening automatically as data flows in.
              </p>
            </div>
          </div>

          {/* Decision 3 */}
          <div className="pt-10 border-t border-dashed border-border mt-10">
            <h3 className="font-[var(--font-sans)] text-xl font-600 text-[oklch(0.22_0.03_250)] mb-3">
              Decision 3: Mid-Flight Onboarding Over Upsell
            </h3>
            <p className="mb-4">
              At the Jan 26 kickoff, the team made a critical prioritization decision that I advocated for: <strong className="text-[oklch(0.22_0.03_250)] font-semibold">focus on mid-flight integration support</strong> (helping advertisers who are already trying to integrate) <strong className="text-[oklch(0.22_0.03_250)] font-semibold">over pLTV upsell</strong> (convincing new advertisers to start).
            </p>
            <div className="bg-[oklch(0.97_0.001_250)] p-4 rounded-md">
              <p className="m-0 text-[0.95rem]">
                <strong className="text-[oklch(0.65_0.15_30)]">Why:</strong> My research showed the biggest drop-off wasn't in awareness — it was in the integration itself. Advertisers who wanted pLTV were getting stuck, not advertisers who didn't know about it. Solving the integration maze would have a higher immediate impact than expanding the top of the funnel.
              </p>
            </div>
          </div>

          {/* Decision 4 */}
          <div className="pt-10 border-t border-dashed border-border mt-10">
            <h3 className="font-[var(--font-sans)] text-xl font-600 text-[oklch(0.22_0.03_250)] mb-3">
              Decision 4: Skip the Upsell Screen, Go Straight to Setup
            </h3>
            <p className="mb-4">
              In the Dec 11 review, I proposed simplifying the journey by <strong className="text-[oklch(0.22_0.03_250)] font-semibold">eliminating a planned introductory/upsell screen</strong> and proceeding directly to setup.
            </p>
            <div className="bg-[oklch(0.97_0.001_250)] p-4 rounded-md">
              <p className="m-0 text-[0.95rem]">
                <strong className="text-[oklch(0.65_0.15_30)]">Why:</strong> Every additional screen in an already-long journey is a potential drop-off point. Advertisers arriving at the onboarding flow have already expressed intent — they don't need to be sold again. I wanted every screen to move them forward.
              </p>
            </div>
          </div>

          {/* Decision 5 */}
          <div className="pt-10 border-t border-dashed border-border mt-10">
            <h3 className="font-[var(--font-sans)] text-xl font-600 text-[oklch(0.22_0.03_250)] mb-3">
              Decision 5: A 6-Stage Lifecycle with Diagnostic Feedback Loops
            </h3>
            <p className="mb-4">
              I designed the lifecycle tracker with 6 explicit stages for delayed pLTV (4 for real-time), each with automated completion triggers:
            </p>
            <ol className="list-none p-0 my-4 space-y-2">
              {[
                "Attributed acquisition events (>100/week)",
                "Sending AppendValue events",
                "Data quality validation",
                "Match rate check (>90%)",
                "Delay compliance (<7 days)",
                "Attributed pLTV events (>100)",
              ].map((item, i) => (
                <li key={i} className="pl-10 relative">
                  <span className="absolute left-0 top-0.5 w-7 h-7 rounded-full bg-[oklch(0.22_0.03_250)] text-white text-xs font-[var(--font-sans)] font-bold flex items-center justify-center">
                    {i + 1}
                  </span>
                  {item}
                </li>
              ))}
            </ol>
            <div className="bg-[oklch(0.97_0.001_250)] p-4 rounded-md mt-4">
              <p className="m-0 text-[0.95rem]">
                <strong className="text-[oklch(0.65_0.15_30)]">Why:</strong> I deliberately separated what had previously been a binary "integrated/not integrated" status into granular stages because my research showed advertisers' #1 frustration was not knowing <em>where</em> they were stuck. Each stage has a clear exit criterion, and critically, each stage connects to the diagnostic system — if a stage fails, the advertiser sees exactly why and what to do about it.
              </p>
            </div>
          </div>
        </div>

        <Figure
          src={images.lifecycle}
          alt="6-stage lifecycle with diagnostic feedback loops"
          caption="The 6-stage lifecycle I designed, with diagnostic feedback loops at every stage."
        />
        <Figure
          src={images.lifecycleAnimation}
          alt="Lifecycle tracker UI animation"
          caption="The lifecycle tracker UI showing real-time progression through each stage."
        />

        <div className="max-w-[720px] mx-auto px-6">
          {/* Decision 6 */}
          <div className="pt-10 border-t border-dashed border-border mt-10">
            <h3 className="font-[var(--font-sans)] text-xl font-600 text-[oklch(0.22_0.03_250)] mb-3">
              Decision 6: Diagnostics as a Core UX Element, Not an Afterthought
            </h3>
            <p className="mb-4">
              This was perhaps my most impactful design decision. I created a comprehensive <strong className="text-[oklch(0.22_0.03_250)] font-semibold">Diagnostic Mapping Framework</strong> (authored March 25, 2026) that systematically translated every possible technical failure into an actionable UI experience.
            </p>
            <p className="mb-4">I structured the framework around the 3 core integration steps:</p>
            <ul className="list-none p-0 my-4 space-y-2">
              <li className="pl-5 relative before:content-[''] before:absolute before:left-0 before:top-[0.6rem] before:w-[6px] before:h-[6px] before:rounded-full before:bg-[oklch(0.65_0.15_30)]">
                <strong className="text-[oklch(0.22_0.03_250)] font-semibold">Step 1: Acquisition Event IDs</strong> — 3 issue types (low join key coverage, placeholder IDs, duplicate IDs)
              </li>
              <li className="pl-5 relative before:content-[''] before:absolute before:left-0 before:top-[0.6rem] before:w-[6px] before:h-[6px] before:rounded-full before:bg-[oklch(0.65_0.15_30)]">
                <strong className="text-[oklch(0.22_0.03_250)] font-semibold">Step 2: AppendValue Data Quality</strong> — 5 issue types (invalid/missing/null/negative predicted_ltv, missing currency)
              </li>
              <li className="pl-5 relative before:content-[''] before:absolute before:left-0 before:top-[0.6rem] before:w-[6px] before:h-[6px] before:rounded-full before:bg-[oklch(0.65_0.15_30)]">
                <strong className="text-[oklch(0.22_0.03_250)] font-semibold">Step 3: Event Matching</strong> — 4 issue types (low lookback rate, dropped events, missing data, mismatched IDs)
              </li>
            </ul>
            <p className="mb-4">
              For each of the <strong className="text-[oklch(0.22_0.03_250)] font-semibold">12 diagnostic types</strong>, I designed cards following a consistent 4-step structure: verify the issue, identify and fix, test implementation, and monitor performance.
            </p>
            <div className="bg-[oklch(0.97_0.001_250)] p-4 rounded-md">
              <p className="m-0 text-[0.95rem]">
                <strong className="text-[oklch(0.65_0.15_30)]">Why:</strong> Generic error messages like "Some of your AppendValue events are sending invalid data" tell the advertiser nothing actionable. By mapping the exact technical failure to a specific, jargon-free explanation with concrete fix steps, I eliminated the need for a Business Engineer to manually investigate and translate. This is what makes the experience truly self-serve.
              </p>
            </div>
          </div>
        </div>

        <Figure
          src={images.diagnostics}
          alt="Diagnostic Mapping Framework"
          caption="The framework I created, mapping 12 issue types across 3 integration steps to actionable diagnostic cards."
        />
        <Figure
          src={images.diagnosticCard}
          alt="Diagnostic card example"
          caption="An example diagnostic card in action — clear issue identification with specific remediation steps."
        />

        <div className="max-w-[720px] mx-auto px-6">
          {/* Decision 7 */}
          <div className="pt-10 border-t border-dashed border-border mt-10">
            <h3 className="font-[var(--font-sans)] text-xl font-600 text-[oklch(0.22_0.03_250)] mb-3">
              Decision 7: Structured Developer Handoff
            </h3>
            <p className="mb-4">
              I designed a <strong className="text-[oklch(0.22_0.03_250)] font-semibold">Send to Developer</strong> feature that packages specific diagnostic details into a structured format that advertisers can forward directly to their engineering teams.
            </p>
            <div className="bg-[oklch(0.97_0.001_250)] p-4 rounded-md">
              <p className="m-0 text-[0.95rem]">
                <strong className="text-[oklch(0.65_0.15_30)]">Why:</strong> My research revealed a critical handoff gap: even when advertisers understood the issue, they couldn't effectively communicate the technical details to their developers. The previous process involved the advertiser contacting their BE, who would investigate, then translate the issue into developer-friendly language. My design cuts out the middleman entirely — the diagnostic card already contains the technical specificity a developer needs.
              </p>
            </div>
          </div>
        </div>

        <Figure
          src={images.sendToDeveloper}
          alt="Send to Developer structured handoff flow"
          caption="The structured handoff flow — advertisers can send specific, actionable technical details directly to their developers."
        />

        <div className="max-w-[720px] mx-auto px-6">
          {/* Decision 8 */}
          <div className="pt-10 border-t border-dashed border-border mt-10">
            <h3 className="font-[var(--font-sans)] text-xl font-600 text-[oklch(0.22_0.03_250)] mb-3">
              Decision 8: Real-Time Feedback and Lifecycle Notifications
            </h3>
            <p className="mb-4">
              In the Dec 11 review, I proposed adding <strong className="text-[oklch(0.22_0.03_250)] font-semibold">real-time feedback loops, notifications, and lifecycle emails</strong> to keep advertisers informed of their integration status. I also advocated for integrating links to the existing test events tool within the onboarding experience.
            </p>
            <div className="bg-[oklch(0.97_0.001_250)] p-4 rounded-md">
              <p className="m-0 text-[0.95rem]">
                <strong className="text-[oklch(0.65_0.15_30)]">Why:</strong> The 80-day timeline wasn't just caused by technical complexity — a significant portion was dead time where advertisers didn't know they needed to take action. Proactive notifications transform a passive waiting experience into an active, guided journey.
              </p>
            </div>
          </div>
        </div>
      </section>

      {/* Architecture */}
      <section className="py-16 border-b border-border">
        <div className="max-w-[720px] mx-auto px-6">
          <SectionLabel>Architecture</SectionLabel>
          <h2 className="font-[var(--font-sans)] text-2xl sm:text-3xl font-700 text-[oklch(0.22_0.03_250)] mb-6 leading-tight">
            How It Works Under the Hood
          </h2>
          <p className="mb-5">
            To design a self-serve experience, I had to deeply understand the technical system. I authored the AppendValue system architecture reference document, tracing the complete data flow:
          </p>
        </div>
        <Figure
          src={images.architecture}
          alt="AppendValue System Architecture"
          caption="The AppendValue architecture I documented — from user purchase through CAPI, acquisition event creation, pLTV calculation, the AppendValue fork, processing pipeline, A2A attribution, and distribution to ML training, ad optimization, and reporting."
        />
        <div className="max-w-[720px] mx-auto px-6">
          <p className="mb-5">
            The system relies on a robust <strong className="text-[oklch(0.22_0.03_250)] font-semibold">Signals Processing Pipeline</strong> that I mapped across 5 stages:
          </p>
        </div>
        <Figure
          src={images.pipeline}
          alt="Signals Processing Pipeline - 5 stages"
          caption="The 5-stage pipeline: Ingestion, Validation, Enrichment, Matching, and Distribution. Understanding this pipeline was critical to my diagnostic design — each stage represents a potential failure point, and my diagnostic cards map directly to specific pipeline stages."
        />
      </section>

      {/* Impact */}
      <section className="py-16 border-b border-border">
        <div className="max-w-[720px] mx-auto px-6">
          <SectionLabel>Impact</SectionLabel>
          <h2 className="font-[var(--font-sans)] text-2xl sm:text-3xl font-700 text-[oklch(0.22_0.03_250)] mb-6 leading-tight">
            Faster Integrations, Better ROAS
          </h2>
          <p className="mb-5">
            The self-serve pLTV onboarding experience launched in Alpha on <strong className="text-[oklch(0.22_0.03_250)] font-semibold">April 16, 2026</strong>, rolling out to 5 initial advertisers (Veeam Software, Churney, Voyantis, Welltech, and one additional). The results have been significant.
          </p>

          <h3 className="font-[var(--font-sans)] text-lg font-600 text-[oklch(0.22_0.03_250)] mb-4 mt-8">
            Alpha Test Performance
          </h3>

          <FadeIn>
            <div className="grid grid-cols-2 sm:grid-cols-4 gap-4 my-6">
              {[
                ["84%", "Win Rate"],
                ["69%", "Positive Rate"],
                ["99%", "Session ID Match"],
                ["Significant", "Time Reduction"],
              ].map(([number, label]) => (
                <div key={label} className="text-center py-6 px-3 border border-border rounded-md">
                  <div className="font-[var(--font-sans)] text-2xl sm:text-3xl font-800 text-[oklch(0.22_0.03_250)] leading-tight">
                    {number}
                  </div>
                  <div className="font-[var(--font-sans)] text-xs uppercase tracking-[0.06em] text-[oklch(0.55_0.02_250)] mt-1">
                    {label}
                  </div>
                </div>
              ))}
            </div>
          </FadeIn>

          <FadeIn>
            <div className="overflow-x-auto border border-border rounded-md my-6">
              <table className="w-full font-[var(--font-sans)] text-[0.9rem]">
                <thead>
                  <tr className="bg-[oklch(0.97_0.001_250)]">
                    <th className="text-left p-3 font-600 text-[oklch(0.22_0.03_250)] text-xs uppercase tracking-[0.06em] border-b-2 border-border">Metric</th>
                    <th className="text-left p-3 font-600 text-[oklch(0.22_0.03_250)] text-xs uppercase tracking-[0.06em] border-b-2 border-border">Result</th>
                    <th className="text-left p-3 font-600 text-[oklch(0.22_0.03_250)] text-xs uppercase tracking-[0.06em] border-b-2 border-border">Significance</th>
                  </tr>
                </thead>
                <tbody>
                  {[
                    ["Win Rate", "84% (11 of 13 tests)", "Proves the self-serve model works — advertisers can successfully integrate without manual BE support."],
                    ["Positive Rate", "69% (9 of 13 tests)", "More than two-thirds of tests showed measurable positive impact on ad performance."],
                    ["Session ID Match Rate", "99% at launch", "Validates the data quality framework — near-perfect linkage between AppendValue and acquisition events."],
                    ["Integration Time", "Significant reduction", "The self-serve flow with real-time feedback eliminates the dead time that inflated the old timeline."],
                  ].map(([metric, result, sig]) => (
                    <tr key={metric} className="border-b border-border last:border-b-0 hover:bg-[oklch(0.97_0.001_250)]">
                      <td className="p-3 font-500">{metric}</td>
                      <td className="p-3 font-600 text-[oklch(0.22_0.03_250)]">{result}</td>
                      <td className="p-3 text-[oklch(0.45_0.02_250)]">{sig}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </FadeIn>

          <h3 className="font-[var(--font-sans)] text-lg font-600 text-[oklch(0.22_0.03_250)] mb-4 mt-10">
            Advertiser Business Impact (ROAS Improvements)
          </h3>
          <p className="mb-5">
            The ultimate measure of pLTV integration success is ad performance. Advertisers who successfully onboarded saw transformative improvements in Return on Ad Spend:
          </p>

          <FadeIn>
            <div className="overflow-x-auto border border-border rounded-md my-6">
              <table className="w-full font-[var(--font-sans)] text-[0.9rem]">
                <thead>
                  <tr className="bg-[oklch(0.97_0.001_250)]">
                    <th className="text-left p-3 font-600 text-[oklch(0.22_0.03_250)] text-xs uppercase tracking-[0.06em] border-b-2 border-border">Advertiser</th>
                    <th className="text-left p-3 font-600 text-[oklch(0.22_0.03_250)] text-xs uppercase tracking-[0.06em] border-b-2 border-border">ROAS Improvement</th>
                    <th className="text-left p-3 font-600 text-[oklch(0.22_0.03_250)] text-xs uppercase tracking-[0.06em] border-b-2 border-border">Context</th>
                  </tr>
                </thead>
                <tbody>
                  {[
                    ["LUISAVIAROMA", "+267%", "Luxury fashion retailer — pLTV data enabled precise high-value customer targeting."],
                    ["Joycity Gaming", "2.7x D14 ROAS, 67% lower CPI", "Mobile gaming — pLTV optimization dramatically reduced cost per install while improving day-14 return."],
                    ["Rivergame", "+34% D30 ROAS", "Gaming — sustained improvement over 30-day attribution window."],
                    ["Brazilian Fintech", "+23% incremental conversions", "Financial services — pLTV signals improved conversion optimization beyond baseline."],
                  ].map(([adv, roas, ctx]) => (
                    <tr key={adv} className="border-b border-border last:border-b-0 hover:bg-[oklch(0.97_0.001_250)]">
                      <td className="p-3 font-500">{adv}</td>
                      <td className="p-3 font-700 text-[oklch(0.22_0.03_250)]">{roas}</td>
                      <td className="p-3 text-[oklch(0.45_0.02_250)]">{ctx}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </FadeIn>

          <h3 className="font-[var(--font-sans)] text-lg font-600 text-[oklch(0.22_0.03_250)] mb-4 mt-10">
            What These Numbers Mean
          </h3>
          <p className="mb-5">
            The <strong className="text-[oklch(0.22_0.03_250)] font-semibold">84% win rate</strong> is particularly significant because it validates the core hypothesis of this project: that advertisers <em>can</em> successfully integrate pLTV data without manual BE support, if given the right tools. The previous process had no comparable self-serve success metric because self-serve didn't exist.
          </p>
          <p className="mb-5">
            The <strong className="text-[oklch(0.22_0.03_250)] font-semibold">99% session ID match rate</strong> validates my diagnostic framework. Match rate was one of the most common failure points I identified in my research — advertisers would send data with mismatched or missing identifiers, and without visibility, the problem would persist for weeks. The lifecycle tracker and diagnostic cards surface these issues immediately, enabling rapid resolution.
          </p>
          <p className="mb-5">
            The <strong className="text-[oklch(0.22_0.03_250)] font-semibold">ROAS improvements of +23% to +267%</strong> demonstrate the business value that was being left on the table by the broken onboarding process. Every day an advertiser spends stuck in the 80-day integration maze is a day they're running campaigns without pLTV optimization — and leaving significant ad performance on the table.
          </p>
        </div>
      </section>

      {/* Contributions */}
      <section className="py-16 border-b border-border">
        <div className="max-w-[720px] mx-auto px-6">
          <SectionLabel>Contributions</SectionLabel>
          <h2 className="font-[var(--font-sans)] text-2xl sm:text-3xl font-700 text-[oklch(0.22_0.03_250)] mb-6 leading-tight">
            Quantified Personal Impact
          </h2>

          <FadeIn>
            <div className="overflow-x-auto border border-border rounded-md my-6">
              <table className="w-full font-[var(--font-sans)] text-[0.9rem]">
                <thead>
                  <tr className="bg-[oklch(0.97_0.001_250)]">
                    <th className="text-left p-3 font-600 text-[oklch(0.22_0.03_250)] text-xs uppercase tracking-[0.06em] border-b-2 border-border">Contribution</th>
                    <th className="text-left p-3 font-600 text-[oklch(0.22_0.03_250)] text-xs uppercase tracking-[0.06em] border-b-2 border-border">Scope</th>
                  </tr>
                </thead>
                <tbody>
                  {[
                    ["Documents authored", "4 foundational project documents (onboarding journey, system architecture, challenges catalog, diagnostic mapping)"],
                    ["Problems identified", "49 integration challenges, distilled into 8 core problem statements"],
                    ["Screens designed", "40+ unique screens and states across Events Manager and Ads Manager"],
                    ["Diagnostic types mapped", "12 specific diagnostics across 3 integration steps, each with a 4-step resolution framework"],
                    ["Health checks automated", "7 eligibility and integration health checks (previously manual BE work)"],
                    ["Lifecycle stages defined", "6 stages for delayed pLTV, 4 for real-time, each with explicit completion triggers"],
                    ["Entry points created", "3 natural onboarding entry points (Dataset Overview, ROAS Tab, L2 Ad Creation)"],
                    ["Design reviews led", "8+ design reviews from Dec 2025 through Apr 2026"],
                    ["Content strings authored", "All onboarding copy, diagnostic card messaging, and integration guide content"],
                  ].map(([contrib, scope]) => (
                    <tr key={contrib} className="border-b border-border last:border-b-0 hover:bg-[oklch(0.97_0.001_250)]">
                      <td className="p-3 font-500 whitespace-nowrap">{contrib}</td>
                      <td className="p-3 text-[oklch(0.45_0.02_250)]">{scope}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </FadeIn>
        </div>
      </section>

      {/* Lessons Learned */}
      <section className="py-16 border-b border-border">
        <div className="max-w-[720px] mx-auto px-6">
          <SectionLabel>Reflections</SectionLabel>
          <h2 className="font-[var(--font-sans)] text-2xl sm:text-3xl font-700 text-[oklch(0.22_0.03_250)] mb-6 leading-tight">
            Lessons Learned
          </h2>

          {[
            ["1. Deep research makes the right solution obvious.", "Spending two months mapping the 80-day journey before designing anything felt slow at the time, but it was the most valuable investment I made. The 49 challenges I identified didn't just inform the solution — they were the solution. Every feature I designed maps directly to a specific, documented pain point. Without that research, I would have been guessing."],
            ["2. Cross-functional alignment requires active design leadership.", "This wasn't a project where I could hand off specs and wait. I led 8+ design reviews, challenged a premature onboarding flow that UXR and I believed would waste engineering cycles, advocated for prioritizing mid-flight support over upsell, and worked directly with engineers on technical wording for diagnostic cards. The UI had to accurately reflect technical reality, and that required me to understand the system architecture deeply enough to have informed opinions in engineering discussions."],
            ["3. Diagnostics are UX, not edge cases.", "This is the lesson I'm most proud of. Error states are often treated as afterthoughts — a generic message that gets written last. I treated diagnostics as a core design surface and invested weeks in mapping every technical failure to a specific, actionable UI experience. That investment is what makes the difference between \"self-serve in theory\" and \"self-serve in practice.\" The 84% win rate validates this approach."],
            ["4. Meet users where they are.", "The three entry points weren't just a nice-to-have — they were essential. Advertisers discover pLTV at different moments in their workflow. A single, buried entry point would have undermined the entire self-serve vision. By integrating onboarding into existing surfaces (Dataset Overview, ROAS Tab, Ad Creation), I reduced the friction of even beginning the journey."],
          ].map(([title, body]) => (
            <FadeIn key={title}>
              <div className="my-6 p-6 bg-[oklch(0.99_0.005_60)] rounded-md">
                <h3 className="font-[var(--font-sans)] text-base font-600 text-[oklch(0.22_0.03_250)] mb-2 mt-0">
                  {title}
                </h3>
                <p className="m-0 text-[0.95rem]">{body}</p>
              </div>
            </FadeIn>
          ))}
        </div>
      </section>

      {/* Footer */}
      <footer className="py-12 text-center">
        <div className="max-w-[720px] mx-auto px-6">
          <p className="text-[oklch(0.55_0.02_250)] italic text-[0.9rem]">
            Thank you to the entire Signals Value CoE team — Ming Yang, Adam Tseng, Annie Lawrence, Fumiya Shinozuka, Nachiket Deshpande, and Chenhui Zhou — and the War Room crew who helped get this across the finish line.
          </p>
        </div>
      </footer>
    </div>
  );
}
