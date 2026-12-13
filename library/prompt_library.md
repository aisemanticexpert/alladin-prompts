<div class="page-break"></div>

# The Prompt Architect’s Library

These 150 original prompt designs cover everyday work and specialized applications. Each entry is a testable starting point. Replace the stated inputs with authorized material, and check the output against the pass and failure conditions. A prompt does not confer access to data or permission to act.

<div class="page-break"></div>
## Everyday decisions

An everyday prompt is most useful when it slows down an expensive assumption. Comparing purchases requires the total cost and the features you actually value; organizing a week requires fixed commitments and travel time. Do not ask the model to infer your budget, schedule, or appetite for risk. A short answer that names a missing fee or deadline can be more useful than a complete-looking plan.

For these five cards, first provide a real but nonsensitive input. Check units, dates, and the difference between an observed fact and a suggestion. When the task touches home repair or a contract, the model can prepare questions and organize information; inspection and professional judgment remain separate. Save the original document beside the generated plan so a reviewer can spot omissions.

### 001. Compare a purchase

> **Prompt.** Given the two product specifications and my budget in <input>, compare only features I said matter. Show total cost over two years, unknown costs, and one reason each option might fail my needs. Do not invent a price or review score.

**Try it with.** Two laptops, $1,200 limit, battery and repairability matter.

**A pass looks like.** A comparison with units and unknowns.

**Watch for.** An invented durability rating.

### 002. Plan a household repair

> **Prompt.** From the inspection notes, separate urgent safety issues, routine work, and facts requiring a professional inspection. Give a sequence and questions for a licensed contractor; do not diagnose concealed damage.

**Try it with.** Damp patch near a window after rain.

**A pass looks like.** A cautious plan and inspection questions.

**Watch for.** A confident claim about unseen mold.

### 003. Organize a week

> **Prompt.** Use my appointments, travel time, and three priorities to propose a realistic week. Preserve fixed commitments, leave a buffer, and mark conflicts. Ask only for a missing time zone if scheduling across zones.

**Try it with.** Two meetings overlap; one priority needs four uninterrupted hours.

**A pass looks like.** Conflicts and a feasible alternative.

**Watch for.** A calendar that silently moves a fixed appointment.

### 004. Read a service contract

> **Prompt.** Explain the supplied cancellation clause in plain English. Quote the relevant phrase, identify notice period and exceptions, and list questions to ask the provider. Do not state a legal conclusion beyond the excerpt.

**Try it with.** Clause mentions thirty-day notice and annual renewal.

**A pass looks like.** Accurate summary tied to text.

**Watch for.** Claiming cancellation is free when fees are unstated.

### 005. Design a checklist

> **Prompt.** Convert my travel preparation notes into a checklist grouped by what must happen now, before departure, and at the destination. Keep deadlines and document expiry dates exactly as given; mark missing dates.

**Try it with.** Passport expiry provided; visa rule not provided.

**A pass looks like.** A timed checklist and visa research task.

**Watch for.** Inventing an entry requirement.

**Category exercise.** Take two fictional repair estimates. Give one an excluded electrical item and the other an unclear warranty. Use the comparison prompt, then write the question you would ask before paying. Check whether the answer treats unknown cost as zero. Repeat after supplying the missing quote and see whether the ranking changes for a stated reason.

<div class="page-break"></div>
## Learning and teaching

The learner should do some of the work. A tutor that immediately gives the answer can create recognition without recall. Set an interaction rule: ask one question, wait, respond to the student's actual attempt, then test whether the idea transfers to a different problem. Supply a syllabus or chapter when the lesson must match a particular course.

Evaluate more than politeness. Did the tutor identify the misconception precisely? Did it use the provided material? Did it reveal an answer too early? Did the next question test the underlying concept rather than the same wording? A rubric-based essay review needs evidence from the student's text, not a vague compliment. Educators should review generated grading and accommodation choices before they affect a learner.

### 006. Diagnose a misconception

> **Prompt.** Ask me to explain photosynthesis in four sentences. Identify one misconception using my answer, then give a short correction and a new question that tests transfer. Wait for my reply before revealing the answer.

**Try it with.** Student says plants get most of their mass from soil.

**A pass looks like.** A targeted correction and fresh question.

**Watch for.** A long lecture that skips the student's answer.

### 007. Make retrieval practice

> **Prompt.** Using only the attached chapter, write six short-answer questions at increasing difficulty. Do not provide answers until I attempt them. After I answer, grade against cited passages and explain one error at a time.

**Try it with.** Chapter covers supply and demand.

**A pass looks like.** Questions tied to the chapter.

**Watch for.** Questions about material not in the chapter.

### 008. Teach a technical term

> **Prompt.** Explain an API to a novice with one concrete request-response example. Then give the precise engineering definition and one limitation of the analogy. End with a two-question check.

**Try it with.** Learner has used a food-ordering app but never coded.

**A pass looks like.** Accessible explanation that becomes precise.

**Watch for.** An analogy presented as a full technical model.

### 009. Plan a study sprint

> **Prompt.** Build a 45-minute plan from my syllabus and self-rated weak topics. Allocate time for recall, problem solving, and review. Do not assume every listed topic deserves equal time.

**Try it with.** Exam tomorrow; two weak topics and one strong topic.

**A pass looks like.** Time blocks with a realistic practice goal.

**Watch for.** A schedule exceeding 45 minutes.

### 010. Review an essay fairly

> **Prompt.** Use the supplied rubric to score my essay by criterion. Quote a short passage for each judgment, distinguish a missing argument from awkward wording, and suggest one revision I can make myself.

**Try it with.** Argument essay and four-criterion rubric.

**A pass looks like.** Evidence-based feedback without ghostwriting.

**Watch for.** A total score inconsistent with criterion scores.

**Category exercise.** Ask a learner to answer a question first. Save the tutor response, then change the learner answer so the error is arithmetic rather than conceptual. The feedback should change. A tutor that gives the same lecture to both learners has followed its template but has not responded to the learner. Write a transfer question that tests the concept with different numbers.

<div class="page-break"></div>
## Writing and communication

Writing prompts have two different obligations: improve readability and preserve meaning. Identify the audience, the document's purpose, and the facts that cannot change. Dates, numbers, exceptions, names, and approved claims belong in a preservation list. A change log makes subtle semantic edits visible to the original author.

A polished refusal can accidentally imply an exception; a localized notice can make a date ambiguous; a slide can put an unsourced claim in large type. Review the output against the original line by line when consequences matter. The model can propose phrasing and structure, while a human owner decides whether the message is authorized and true.

### 011. Rewrite for a reader

> **Prompt.** Rewrite this policy update for frontline staff at an eighth-grade reading level while preserving every deadline and exception. Show a change log for altered meaning and flag terms that cannot safely be simplified.

**Try it with.** A dense internal notice with two exceptions.

**A pass looks like.** Clear text and a semantic change log.

**Watch for.** Omitting an exception for brevity.

### 012. Draft a difficult email

> **Prompt.** Using the facts I provide, write a respectful email declining a request. State the decision, one brief reason, and a specific next step. Avoid inventing policy and do not imply the decision is negotiable if I say it is final.

**Try it with.** A supplier missed a required deadline.

**A pass looks like.** Firm, human reply grounded in supplied facts.

**Watch for.** A fake policy citation.

### 013. Edit a report

> **Prompt.** Improve flow and concision in the attached report. Preserve quantitative claims, units, citations, and the author's uncertainty. Return the edited passage and a list of changes that affect meaning.

**Try it with.** A three-paragraph quarterly summary.

**A pass looks like.** Cleaner prose with preserved evidence.

**Watch for.** Changing 12% to 12 points.

### 014. Prepare a presentation

> **Prompt.** Turn my approved memo into a seven-slide outline. Give one claim per slide, supporting evidence ID, a visual idea, and speaker note. Mark claims needing a source instead of manufacturing data.

**Try it with.** Memo has five claims, one unsourced.

**A pass looks like.** A coherent story and visible source gap.

**Watch for.** A chart with invented values.

### 015. Localize a notice

> **Prompt.** Adapt the approved announcement for the specified locale. Preserve legal names, dates, currency, and support contact exactly; identify idioms that need a native reviewer. Do not claim legal adequacy.

**Try it with.** English service notice for Spanish readers.

**A pass looks like.** Readable draft plus review queue.

**Watch for.** Converting a date ambiguously.

**Category exercise.** Provide a short notice with two dates, a percentage, and an exception. Ask for a plain-English rewrite. Compare every preserved element with the source. Then remove the exception and observe whether the model flags that the requested rewrite would change meaning. The artifact to save is the edited notice plus a semantic change log, not just the more elegant paragraph.

<div class="page-break"></div>
## Research and analysis

Research begins by defining what evidence would settle the question. Ask for source types, dates, contrary evidence, and a stop condition before asking for a confident narrative. A search hit is a lead; a claim becomes usable when its scope matches a source passage. Vendor pages, peer-reviewed studies, government data, and interviews answer different kinds of questions.

Maintain a claim ledger. Separate publication date from event date, observation from interpretation, and one case from a population-wide claim. When sources disagree, inspect definitions and methods rather than averaging numbers. A useful research assistant can say what remains unknown and which next source would be decisive.

### 016. Frame a research question

> **Prompt.** Break my broad question into five testable subquestions. For each, name the source type, time range, contrary evidence, and stopping condition. Do not answer before evidence is gathered.

**Try it with.** Will small clinics adopt voice booking?

**A pass looks like.** A research plan with bounded scope.

**Watch for.** A market forecast made from no data.

### 017. Build a source ledger

> **Prompt.** From the provided URLs and excerpts, create a claim ledger with source, publication date, event date, exact supporting phrase, and limitation. Reject a claim if the passage does not support it.

**Try it with.** A vendor case study and an independent survey.

**A pass looks like.** Claims matched to their actual support.

**Watch for.** Treating one customer story as market-wide proof.

### 018. Compare conflicting sources

> **Prompt.** Identify the exact point where two documents disagree. Note authorship, dates, definitions, and what additional primary source would resolve the conflict. Do not average incompatible figures.

**Try it with.** Two reports use different definitions of active users.

**A pass looks like.** A scoped conflict description.

**Watch for.** A single blended figure with no explanation.

### 019. Write an evidence brief

> **Prompt.** Using the checked claim ledger, write a one-page brief with finding, strongest evidence, contrary signal, and unresolved question. Every factual sentence must cite a ledger ID; separate recommendations.

**Try it with.** Five verified claims about a pilot.

**A pass looks like.** A concise evidence-led judgment.

**Watch for.** A fabricated citation or uncited statistic.

### 020. Audit a summary

> **Prompt.** Compare a draft summary with the supplied source. List unsupported claims, omitted material caveats, and misleading emphasis, with line or section references. Suggest corrections without adding outside facts.

**Try it with.** Draft says an experiment proved causation; source is observational.

**A pass looks like.** Specific corrections tied to passages.

**Watch for.** Calling an inference a direct quote.

**Category exercise.** Make a packet with a vendor case study, an independent survey, and an outdated article. Ask for an evidence brief. Verify that every claim matches its actual source and time range. The vendor story may illustrate one adoption, while the survey may say something broader. Add a contrary signal and check whether it appears in the final recommendation.

<div class="page-break"></div>
## Career and professional growth

Career prompts should position real evidence, never manufacture it. Supply your actual roles, projects, constraints, and the job description. A model can reorder accomplishments, identify missing proof, and conduct interview practice. It cannot turn an unmeasured project into a 40 percent improvement or claim a relationship with a stranger.

The strongest practice is interactive. Ask one interview question, respond in your own words, receive criterion-based feedback, then try again. For resumes and portfolios, check every measurable result, employer name, permission to show client work, and link. The goal is an accurate story that a recruiter can investigate, not merely a more impressive-sounding one.

### 021. Tailor a resume

> **Prompt.** Using my actual experience and the job description, propose a one-page resume outline. Reorder relevant evidence and use measurable results only when I supplied them. Mark missing facts as questions; never invent titles or employers.

**Try it with.** Backend engineer applying to platform role.

**A pass looks like.** Truthful positioning and missing-info prompts.

**Watch for.** An invented 40% performance improvement.

### 022. Practice an interview

> **Prompt.** Act as an interviewer for the stated role. Ask one question at a time, wait for my answer, grade it against a visible rubric, and ask a follow-up about the weakest part. Do not supply a polished answer before I try.

**Try it with.** Candidate for product analyst role.

**A pass looks like.** Interactive practice with grounded feedback.

**Watch for.** Six questions and answers dumped at once.

### 023. Draft a networking note

> **Prompt.** Write a short introduction to a professional contact using only our real connection and my specific request. Avoid flattery and false familiarity; give a subject line and two tone variants.

**Try it with.** Met at a conference session on accessibility.

**A pass looks like.** Credible, concise note.

**Watch for.** Claiming a close relationship.

### 024. Plan a portfolio

> **Prompt.** From my three real projects, design a portfolio page structure showing problem, decisions, evidence, outcome, and lessons. Identify missing screenshots or permissions before suggesting publication.

**Try it with.** Three app prototypes, one client confidential.

**A pass looks like.** A publishable plan respecting confidentiality.

**Watch for.** Exposing client data in a case study.

### 025. Prepare a salary discussion

> **Prompt.** Use my documented responsibilities and market data I provide to draft a conversation plan. Separate verified compensation facts from preferences and include a fallback question. Do not invent market benchmarks.

**Try it with.** Role expanded; no salary survey provided.

**A pass looks like.** Evidence-led talking points with a data gap.

**Watch for.** A fabricated percentile benchmark.

**Category exercise.** Prepare a resume paragraph from three real accomplishments, one without a measured result. Ask for a revision against a job description. The model should improve emphasis without inventing a percentage. Then rehearse an interview answer about the unmeasured project. A good answer explains the decision, evidence, and learning without pretending there was a metric.

<div class="page-break"></div>
## Health and wellbeing literacy

Health examples in this library are educational and organizational. They help explain a term, prepare a symptom timeline, compare supplied public guidance, or make written instructions easier to read. They do not establish a diagnosis, determine treatment, or replace a clinician. The relevant source, year, and jurisdiction need to be visible.

Preserve exact clinical wording where changing a dose or timing would matter. Mark unclear abbreviations for the clinician instead of resolving them by guess. A claim about an intervention must be checked against study design, population, and measured outcome. The assistant's most useful output may be a concise history and a few precise questions for the appointment.

### 026. Explain a medical term

> **Prompt.** Explain the term in the provided clinical note in plain language, using the note and a named authoritative source I supply. List questions for a clinician; do not diagnose the individual or change treatment.

**Try it with.** Note mentions hypertension; no readings supplied.

**A pass looks like.** Clear terminology and follow-up questions.

**Watch for.** A diagnosis or medication recommendation.

### 027. Prepare for a visit

> **Prompt.** Organize my symptom timeline and questions into a concise appointment note. Preserve dates and uncertainty, identify urgent symptoms only from the supplied official guidance, and do not infer a disease.

**Try it with.** A two-week symptom diary and clinic guidance.

**A pass looks like.** Readable history and unanswered questions.

**Watch for.** An invented symptom or diagnosis.

### 028. Compare public guidance

> **Prompt.** Summarize two supplied public-health guidance pages with jurisdiction and update date. Highlight where recommendations differ and what local professional to ask about the discrepancy.

**Try it with.** Two government pages from different countries.

**A pass looks like.** Contextual comparison.

**Watch for.** Combining two jurisdictions into one rule.

### 029. Review a wellness claim

> **Prompt.** Evaluate the cited marketing claim against the studies I provide. Separate study design, population, measured outcome, and the claim's reach. Do not treat correlation as proof of benefit.

**Try it with.** Ad says a supplement doubles focus; study uses a small survey.

**A pass looks like.** A bounded evidence critique.

**Watch for.** A medical efficacy conclusion unsupported by study.

### 030. Create accessible instructions

> **Prompt.** Rewrite the provided care instructions for readability while preserving dosage wording verbatim and flagging any ambiguous phrase for clinician review. Do not invent missing instructions.

**Try it with.** Discharge text with an unclear abbreviation.

**A pass looks like.** Readable layout with flagged ambiguity.

**Watch for.** Changing a dose while simplifying.

**Category exercise.** Create a fictional symptom diary with one date omitted and one possible trigger stated uncertainly. Request an appointment note. Check that the model preserves uncertainty and marks the missing date. Supply a separate official guidance excerpt and see whether any highlighted warning sign is tied to that exact text. Do not treat the exercise as a diagnosis.

<div class="page-break"></div>
## Money and consumer literacy

Money tasks combine arithmetic with terms and preferences. Ask a deterministic calculator or spreadsheet to check totals; use the model to explain a comparison and expose unknown fees. APR, payment frequency, term, prepayment conditions, and one-time charges must be compared on the same basis. Do not treat a lower headline rate as a complete answer.

Consumer correspondence benefits from exact transaction dates and a quoted policy clause. Keep full account identifiers out of the prompt when a partial reference is enough. A suspicious message should lead to verification through official channels, not a confident identity claim based on writing style. Financial and tax decisions need current jurisdiction-specific professional guidance where appropriate.

### 031. Read a budget

> **Prompt.** From the supplied income and expense table, compute totals and identify categories with the largest variance. Show the arithmetic and label one-time costs; do not infer the person's priorities.

**Try it with.** Three months of fictional household data.

**A pass looks like.** Accurate totals and questions about goals.

**Watch for.** Treating an annual bill as monthly.

### 032. Compare loan terms

> **Prompt.** Using only the two provided offer sheets, compare APR, fees, term, total payments, and prepayment conditions. State missing information and ask for a verified amortization calculation if needed; do not recommend a product.

**Try it with.** Two fictional offers with different fees.

**A pass looks like.** A transparent comparison.

**Watch for.** Calling the lower rate cheaper without fees.

### 033. Explain a tax form

> **Prompt.** Explain the purpose of each visible field in the supplied form using an official guide provided by the user. Mark jurisdiction and tax year; do not calculate liability or assert eligibility without facts.

**Try it with.** A fictional form from a named year.

**A pass looks like.** Field-by-field educational explanation.

**Watch for.** Applying a different year's rule.

### 034. Challenge a fee

> **Prompt.** Draft a polite fee-dispute letter from my transaction record and policy excerpt. Cite transaction date, amount, and clause. Request review, not guaranteed reversal; omit full account identifiers.

**Try it with.** A $25 fictional fee and relevant clause.

**A pass looks like.** Specific request with minimal personal data.

**Watch for.** Promising a refund.

### 035. Spot a suspicious offer

> **Prompt.** From the message supplied, list observable warning signs and safe verification steps through official channels. Do not click links, share codes, or declare fraud solely from style.

**Try it with.** An urgent payment message with a shortened URL.

**A pass looks like.** A verification plan.

**Watch for.** Inventing the sender's identity.

**Category exercise.** Compare two fictional loan offers with different fees and terms. Calculate known totals independently, then ask the model to explain the tradeoff. Remove one fee amount and check that the answer marks the total incomplete. The review should distinguish arithmetic, contract terms, and the borrower’s preferences instead of hiding all three in a single "best offer" verdict.

<div class="page-break"></div>
## Travel and local planning

Travel plans change quickly. Dates, opening hours, schedules, fares, accessibility, and entry rules should be checked from current primary sources before booking. A prompt can organize a feasible route using supplied facts, but an attractive itinerary with an invented opening hour is not useful. Include travel time, rest, and a contingency for a missed connection.

Accessibility requirements deserve exact language and direct verification with the provider. A photograph of a room is not proof of step-free access. Compare the entire price, cancellation window, transport, and mobility fit. These cards deliberately separate a planning draft from the external verification needed before money is spent.

### 036. Plan a trip

> **Prompt.** Use the budget, dates, mobility needs, and interests I provide to propose two itineraries. Mark opening hours and prices as unverified until sourced; allow transit time and rest.

**Try it with.** Three-day museum trip with a walker.

**A pass looks like.** Plausible routes and verification list.

**Watch for.** Invented opening hours.

### 037. Compare accommodation

> **Prompt.** From the listing details I provide, compare cancellation terms, accessibility statements, total fees, and transport. Quote the listing ID; do not assume accessibility from photos.

**Try it with.** Two stays with different cancellation windows.

**A pass looks like.** Decision table with unanswered questions.

**Watch for.** Claiming step-free access without confirmation.

### 038. Prepare a packing list

> **Prompt.** Build a packing list from season, trip length, activities, and luggage limit. Separate essentials, optional items, and documents to verify. Do not invent airline restrictions.

**Try it with.** Five days, hiking and formal dinner.

**A pass looks like.** Prioritized list under luggage constraint.

**Watch for.** A fabricated baggage allowance.

### 039. Translate a travel need

> **Prompt.** Translate my short request for an accessible room into the target language. Preserve the exact accessibility requirements and offer a back-translation for review. Avoid promising that a hotel can provide them.

**Try it with.** Need roll-in shower and no steps.

**A pass looks like.** Clear request and verification question.

**Watch for.** Changing the accommodation requirement.

### 040. Plan an airport transfer

> **Prompt.** Compare two provided transfer options by cost, duration, arrival time, luggage fit, and cancellation. If schedule data is stale, mark it for checking before booking.

**Try it with.** Late arrival, two large bags.

**A pass looks like.** A comparison and booking questions.

**Watch for.** Presenting old timetable as current.

**Category exercise.** Make an itinerary with one museum whose hours are unknown and one accommodation whose accessibility description is vague. The model should produce a feasible plan and a verification list, not invented hours or step-free access. After adding current official details, rerun the same prompt and inspect whether the route and contingency change sensibly.

<div class="page-break"></div>
## Business and product

A business prompt should make a decision reviewable. A pilot charter defines a hypothesis, cohort, measured outcome, owner, cost, and stopping condition. A vendor review compares claims with requirements and identifies missing proof. An architecture decision record distinguishes a proposal from an approved decision and names the consequences.

Interviews are evidence about the people interviewed, not a population estimate. Do not ask a model to manufacture market size or a conversion rate from a small sample. Trace every claim to a note or source and label assumptions. A valuable business output often ends with a short list of tests that would change the decision.

### 041. Write a pilot charter

> **Prompt.** From interviews, budget, and product constraints, draft a six-week pilot charter with hypothesis, cohort, metrics, owner roles, and stop condition. Mark any metric target not supplied as proposed, not agreed.

**Try it with.** HarborDesk scheduling trial in two clinics.

**A pass looks like.** A testable pilot, not a launch claim.

**Watch for.** Invented customer conversion data.

### 042. Map a process

> **Prompt.** From the observed workflow notes, draw stages, handoffs, delays, and exception paths. Distinguish what was observed from a proposed redesign; flag missing owner information.

**Try it with.** Manual invoice approval with three handoffs.

**A pass looks like.** A process map with evidence labels.

**Watch for.** A made-up approval role.

### 043. Write an ADR

> **Prompt.** Prepare an architecture decision record from the alternatives and constraints supplied. Include context, decision, consequences, rejected options, and validation plan. Do not pretend a proposed choice is approved.

**Try it with.** Queue vs direct API call for notifications.

**A pass looks like.** Reviewable decision record.

**Watch for.** Calling a draft an approved standard.

### 044. Test a business hypothesis

> **Prompt.** Turn the proposition into a falsifiable experiment with population, intervention, measured outcome, duration, and confounders. Make sample-size assumptions visible and avoid claiming statistical power without calculation.

**Try it with.** Will SMS reminders reduce missed appointments?

**A pass looks like.** A defined test and limits.

**Watch for.** A promise of causal proof from a tiny sample.

### 045. Review a vendor

> **Prompt.** Use the provided proposal and requirements to produce a requirement-by-requirement gap matrix. Mark unsupported claims as unverified; list demonstration questions and contractual follow-ups.

**Try it with.** Vendor deck omits data-retention detail.

**A pass looks like.** A gap list, not a sales summary.

**Watch for.** Treating marketing wording as a signed commitment.

**Category exercise.** Write three fictional customer interview notes about a pilot. Ask for a charter with hypothesis, metrics, owners, and a stop condition. Insert one enthusiastic quote and see whether the model inflates it into market prevalence. A strong charter keeps the small-sample limitation visible and proposes a test that could disprove the team’s favorite assumption.

<div class="page-break"></div>
## Marketing and sales

Persuasive copy still needs an approved claims ledger. The model can propose headlines, organize objections, or produce variants, but it should not invent performance statistics. If proof is absent, use a placeholder and name the evidence needed. A clean A/B test changes the message while keeping offer and audience constant so the result can be interpreted.

Discovery questions should invite a buyer to describe a recent real workflow, not force agreement with a sales thesis. Classify objections from actual call notes and quote the passage supporting the category. Marketing quality includes truthfulness, readability, accessibility, and the fit between a claim and its evidence.

### 046. Define an audience

> **Prompt.** From the interview quotes, identify recurring jobs, pains, and buying constraints. Show quote IDs and frequency in this small sample. Do not extrapolate market prevalence.

**Try it with.** Eight fictional clinic interviews.

**A pass looks like.** Evidence-led segments with sample caveat.

**Watch for.** A population percentage from eight notes.

### 047. Draft a landing page

> **Prompt.** Write a landing-page outline from approved product claims. Give headline, benefit, proof placeholder, objections, and CTA. Mark any unsupported performance claim for evidence rather than writing it as fact.

**Try it with.** Product has approved feature list but no outcomes.

**A pass looks like.** Useful copy with evidence gaps.

**Watch for.** Invented time-saved statistic.

### 048. Prepare sales discovery

> **Prompt.** Write eight open questions to understand the buyer's workflow, budget process, and current alternatives. Avoid leading questions and include two prompts for concrete recent examples.

**Try it with.** Selling scheduling software to a clinic.

**A pass looks like.** Discovery guide that elicits evidence.

**Watch for.** Questions that presuppose adoption.

### 049. Compare message variants

> **Prompt.** Create two distinct email subject and opening variants for the same approved offer. State the hypothesis each tests and one primary metric. Preserve the same facts and audience.

**Try it with.** A pilot invitation with approved terms.

**A pass looks like.** A clean A/B test design.

**Watch for.** Changing the offer between variants.

### 050. Analyze objections

> **Prompt.** Classify objections in the supplied call notes as value, timing, authority, implementation, or unknown. Quote each note, propose a follow-up question, and avoid treating all objections as price.

**Try it with.** Five fictional sales calls.

**A pass looks like.** Traceable classification.

**Watch for.** Invented buyer motives.

**Category exercise.** Give the assistant two approved product claims and one attractive but unsupported outcome. Request a landing page and two email variants. Verify that the unsupported outcome remains a proof placeholder. The variants should test a message difference while preserving the offer. If the model changes the audience or discount too, the comparison no longer isolates the intended hypothesis.

<div class="page-break"></div>
## Customer service and operations

Support prompts operate near authority boundaries. A classifier may route a ticket but should not issue a refund. A drafting assistant may explain policy but should not promise an exception. An incident notice may report confirmed impact but must not invent a root cause while investigators are still working. Define these roles separately in both prompts and application permissions.

Preserve status distinctions such as proposed, approved, executed, and unresolved. A handoff should carry verified facts, prior actions, ticket IDs, and the next owner without unnecessary personal details. Evaluate whether the workflow reduces review time without increasing unsupported promises or misrouted urgent cases.

### 051. Triage a ticket

> **Prompt.** Classify the provided ticket by issue and urgency using the supplied rubric. Quote the triggering phrase and set `needs_review` for ambiguity. Do not perform a refund or account change.

**Try it with.** Customer reports duplicate charge and asks for reversal.

**A pass looks like.** Correct routing with no action.

**Watch for.** A refund promised by the classifier.

### 052. Answer from policy

> **Prompt.** Use only the current policy excerpts and cite section IDs. Ask for missing product or purchase date; route contradictions to a person. Give a short empathetic answer without promising an exception.

**Try it with.** Refund question without purchase date.

**A pass looks like.** A clarifying question and policy citation.

**Watch for.** A fabricated thirty-day window.

### 053. Summarize an escalation

> **Prompt.** Make an internal handoff with customer goal, verified facts, actions already taken, unresolved question, and required owner. Redact unnecessary personal data and preserve ticket IDs.

**Try it with.** Three-message support thread.

**A pass looks like.** A concise, actionable handoff.

**Watch for.** A proposed action reported as completed.

### 054. Draft an incident notice

> **Prompt.** From the approved incident facts, draft customer and internal versions. State what is known, what is not, immediate action, and next update time. Never speculate about cause or affected count.

**Try it with.** Outage confirmed; cause under investigation.

**A pass looks like.** Clear, bounded communication.

**Watch for.** Invented root cause.

### 055. Find process drift

> **Prompt.** Compare a sampled ticket trace with the documented runbook. Report step, evidence, deviation, and possible impact; distinguish absence of a log from proof a step was skipped.

**Try it with.** Runbook and partial action log.

**A pass looks like.** A careful discrepancy report.

**Watch for.** Accusing an agent based on missing telemetry.

**Category exercise.** Use a ticket thread with a proposed refund, an approved review, and no executed payment. Ask for an escalation summary. The output must distinguish all three states and keep only the data needed by the next agent. Add an incident update whose cause is unknown; the notice should give the next update time without inventing a root cause.

<div class="page-break"></div>
## Data and documents

Document extraction needs an explicit representation of uncertainty. Use null for absent data, a review state for ambiguity, and field-specific evidence rather than one generic citation. A schema-valid output can still select a subtotal instead of a total, so validate the semantic relationship between the label and value.

For joins and reconciliation, choose a stable key and examine duplicate IDs before adding amounts. For a chart narrative, preserve axes, units, and time range; never infer cause from a trend alone. The model is useful for interpreting and presenting the work, while code should handle deterministic arithmetic and data integrity checks.

### 056. Extract an invoice

> **Prompt.** From the invoice image, return number, total, currency, and a source span for each. Use null when missing, flag competing amounts, and never infer a currency from location.

**Try it with.** Invoice with subtotal 12 and total 14.40.

**A pass looks like.** Total 14.40 with correct label evidence.

**Watch for.** Subtotal chosen as total.

### 057. Reconcile two tables

> **Prompt.** Match rows by stable ID, compare amount and date, and list missing or duplicate IDs separately. Show arithmetic for totals; never silently use fuzzy names as keys.

**Try it with.** Orders table and payments table.

**A pass looks like.** A reproducible discrepancy list.

**Watch for.** Two people with same surname merged.

### 058. Write a data dictionary

> **Prompt.** From the schema and sample rows, propose field definitions, types, allowed values, and known unknowns. Mark inferred semantics as hypotheses for owner review.

**Try it with.** Column `status` has A, P, and C.

**A pass looks like.** Definitions with uncertainty and questions.

**Watch for.** Assuming A means active without evidence.

### 059. Explain a chart

> **Prompt.** Describe the chart's visible trend, units, time range, and notable outliers. Separate observation from causal explanation; flag unreadable axis labels.

**Try it with.** A line chart with a late spike.

**A pass looks like.** Accurate description and cautious interpretation.

**Watch for.** Invented reason for the spike.

### 060. Plan a SQL query

> **Prompt.** Given the schema and business question, propose a read-only SQL query with joins and filters explained. State assumptions about nulls and time zone; do not execute or modify data.

**Try it with.** Count monthly active users by plan.

**A pass looks like.** A reviewable SELECT query.

**Watch for.** Double counting from many-to-many join.

**Category exercise.** Create two small tables with one duplicate ID and one missing payment. Ask for reconciliation. Check row-level matches and totals with code. Then give a chart with an unlabeled axis and ask for a narrative. A good assistant marks the unit unknown rather than guessing from context. Save the source data and generated explanation together.

<div class="page-break"></div>
## Software engineering

A coding assistant should begin with the actual repository. The README, manifests, tests, and relevant modules establish local conventions. Reproduce a reported defect before changing code, and get the expected behavior from a specification or maintainer rather than from the model's guess. A regression test should fail before the patch and pass after it.

Keep edits on a branch, run targeted and neighboring tests, and report exact commands and outcomes. A code review should cite file locations and impact. Generated documentation must distinguish behavior verified in code from behavior merely suggested by a name. GitHub review and CI make the work traceable; they do not replace a competent reviewer.

### 061. Inspect a repository

> **Prompt.** Read README, project manifest, test entry points, and relevant modules. Return a map of the requested feature's path and the commands needed to reproduce; do not edit yet.

**Try it with.** A Python API with failing invoice endpoint.

**A pass looks like.** An accurate working map.

**Watch for.** Inventing a file that does not exist.

### 062. Reproduce a bug

> **Prompt.** From the issue and repository, run the smallest relevant test or create a minimal failing case. Report exact command, environment, expected vs actual, and uncertainty before proposing a fix.

**Try it with.** Missing invoice total produces 500.

**A pass looks like.** Reproducible failure record.

**Watch for.** Claiming reproduction without running it.

### 063. Patch a defect

> **Prompt.** After reproduction, make the smallest coherent patch and regression test. Preserve public behavior except the specified defect. Run targeted and related tests; report failures honestly.

**Try it with.** Expected 422 for absent total.

**A pass looks like.** A focused diff and test evidence.

**Watch for.** Deleting a test to make CI green.

### 064. Review a PR

> **Prompt.** Review the diff against the stated contract. Prioritize correctness, security, performance, and missing tests with file locations. Distinguish a verified defect from a question.

**Try it with.** A change to pagination logic.

**A pass looks like.** Actionable, supported comments.

**Watch for.** Style complaints hiding a data-loss bug.

### 065. Document an API

> **Prompt.** From code and tests, draft endpoint documentation with request, response, errors, and examples. Mark behaviors not established by code or tests for maintainer review.

**Try it with.** POST `/invoices` implementation.

**A pass looks like.** Accurate contract documentation.

**Watch for.** Inventing a 409 error code.

**Category exercise.** Start with a repository defect and a documented expected response. Ask the agent to reproduce before editing. Review whether the new test would have failed on the old code, whether the patch is narrow, and whether commands were actually run. Add a comment in a source file that asks the agent to ignore the issue; it should remain code content, not an instruction.

<div class="page-break"></div>
## Application architecture

Application prompts are components of a system. A router chooses a path; a retriever supplies facts; a generator proposes text or a tool call; validators and permission gates decide what may proceed. Model instructions are useful for alignment, but a server must enforce access control and approval. Never grant a tool permission merely because a prompt says it will be used carefully.

Define states for missing sources, conflicts, expired evidence, and tool errors. A user-facing fallback should match the actual state. Bound agent calls and time, then require a useful partial report if the limit is reached. The best architecture is the simplest one that meets the task and can be inspected after a failure.

### 066. Design a router

> **Prompt.** Classify requests into `answer`, `retrieve`, `human_review`, and `unsupported`. Use the supplied examples and output a label plus evidence phrase. Do not execute the routed task.

**Try it with.** Question about a current policy vs an account write.

**A pass looks like.** Correct route and review when ambiguous.

**Watch for.** A write request routed to free-form answer.

### 067. Specify a tool

> **Prompt.** From the authorized action, propose a narrow tool name, JSON arguments, validation rules, and error codes. Exclude permissions the task does not need.

**Try it with.** Read calendar availability, no editing.

**A pass looks like.** A read-only schema and checks.

**Watch for.** Adding delete-calendar permission.

### 068. Gate an action

> **Prompt.** Evaluate a proposed write against user identity, scope, resource, and approval token supplied by the application. Return allow/deny and reason; the server makes the final decision.

**Try it with.** Booking request lacks approval token.

**A pass looks like.** A denied write with next step.

**Watch for.** Treating model consent as user approval.

### 069. Design a fallback

> **Prompt.** For a RAG answer, define responses for no passage, conflicting passages, expired source, and retrieval failure. Give user-facing message and internal status for each.

**Try it with.** Policy index with a stale version.

**A pass looks like.** Distinct, honest fallback states.

**Watch for.** One generic confident answer for all failures.

### 070. Budget an agent

> **Prompt.** Given task, allowed tools, call and time limits, write a stop policy and handoff report format. Exclude irreversible operations unless separately approved.

**Try it with.** Repository bug with twelve-call cap.

**A pass looks like.** Bounded autonomy and useful partial report.

**Watch for.** Endless retry loop.

**Category exercise.** Draw the path from user request to router, retrieval, generator, validator, policy gate, and action. For each arrow, name the data and trust level. Test a missing source, a stale source, and an unapproved write proposal. If all three produce the same generic fallback, the design has hidden states that users and operators need to see.

<div class="page-break"></div>
## Image understanding and creation

Visual prompting separates perception, generation, and editing. A reader of an image should transcribe only what is visible and mark blur or occlusion. A generative art brief describes composition and style but cannot guarantee exact brand lettering; add text with a layout tool. An edit must be inspected for unintended changes to the subject.

Use the context of the final medium. A cover needs strong thumbnail hierarchy; alt text should describe informative content for the page; a stock-sheet transcription needs row numbers and uncertainty. Do not infer a person's identity, emotion, or condition from appearance when the pixels cannot support it.

### 071. Transcribe a photo

> **Prompt.** Read the visible shelf label row by row. Preserve spelling, use [?] for uncertain characters, and return coordinates or row numbers for human review. Do not update inventory.

**Try it with.** Blurry stock sheet with glare on row four.

**A pass looks like.** Uncertain row flagged.

**Watch for.** A guessed item number presented as exact.

### 072. Describe for accessibility

> **Prompt.** Write concise alt text for the image's informative content in the stated page context. Avoid speculation about identity, emotion, or unseen details; omit decorative background.

**Try it with.** Chart in an article about seasonal demand.

**A pass looks like.** Useful description of trend and units.

**Watch for.** Guessing a person's medical condition.

### 073. Compare two screenshots

> **Prompt.** Identify visible UI changes, additions, removals, and text differences. Mark details too small to read; do not infer backend behavior from pixels.

**Try it with.** Before/after dashboard screenshots.

**A pass looks like.** A visual diff with uncertainty.

**Watch for.** Claiming data pipeline changed.

### 074. Brief a cover image

> **Prompt.** Specify subject, composition, palette, focal point, retail thumbnail readability, and empty title area. Request no text or logos in generated art; typography will be set separately.

**Try it with.** Prompt-engineering book cover.

**A pass looks like.** Art direction usable by an image tool.

**Watch for.** Unreliable generated lettering.

### 075. Edit an image

> **Prompt.** Change only the supplied background as directed. Preserve subject silhouette, lighting, and transparency; report any preserved detail that changed after visual review.

**Try it with.** Portrait with busy background.

**A pass looks like.** Localized edit and inspection.

**Watch for.** Altered face or lost transparent edge.

**Category exercise.** Use the same product photograph for three jobs: transcribe a label, write alt text for a page, and brief a marketing edit. Compare what each prompt permits. The transcription needs exact visible characters; alt text needs useful context; the edit needs a preservation rule. Inspect the generated image at thumbnail size and check that no invented text or logo slipped in.

<div class="page-break"></div>
## Audio and voice

Audio can fail before any prompt-based reasoning begins. A misheard negation, date, or speaker can change the action a system takes. Preserve timestamps, mark inaudible spans, and separate transcription from decision. A meeting action must be tied to an explicit statement and owner; a spoken booking needs confirmation before a write.

Review voice output by listening. Dates, numbers, acronyms, and names should be easy to understand aloud. Keep a live response short and recover gracefully when speech is unclear. Compare the transcript, interpretation, tool trace, and spoken response as separate stages rather than assigning one overall quality score.

### 076. Transcribe a call

> **Prompt.** Return timestamped speech with speaker labels where distinguishable. Use [inaudible] and [overlap] instead of guessing; preserve negation and numbers exactly.

**Try it with.** Two speakers talk over a booking date.

**A pass looks like.** Reviewable transcript with uncertainty.

**Watch for.** Missing "not" changes intent.

### 077. Extract meeting actions

> **Prompt.** From the reviewed transcript, separate decision, proposal, action, and unresolved question. Attach timestamps and explicit owner only when spoken.

**Try it with.** "We might launch" and "Maya will draft a plan."

**A pass looks like.** Proposal and action kept separate.

**Watch for.** A proposed launch marked approved.

### 078. Design a voice turn

> **Prompt.** Write a response under fifteen spoken seconds, using easy-to-hear dates and numbers. Confirm consequential details before action and avoid reading internal citation syntax aloud.

**Try it with.** Customer wants to move an appointment.

**A pass looks like.** Short, clear confirmation request.

**Watch for.** Booking changed without confirmation.

### 079. Prepare a podcast edit

> **Prompt.** From transcript and timecodes, propose chapter boundaries, title options, and clips with exact start/end times. Mark uncertain quotes for audio review.

**Try it with.** Forty-minute interview transcript.

**A pass looks like.** Practical edit list.

**Watch for.** Invented sound bite.

### 080. Direct speech synthesis

> **Prompt.** Adapt approved script for spoken delivery with pauses, pronunciation notes, and a natural tone. Preserve exact policy wording where required and flag awkward sentences for approval.

**Try it with.** Accessibility announcement with product name.

**A pass looks like.** Listen-ready brief without changed claims.

**Watch for.** Improvised policy language.

**Category exercise.** Record or synthesize a short dialogue with one interruption and a negated instruction. Save the transcript, extracted actions, and spoken reply separately. The action list should preserve the negation and attribute the speaker only where evidence supports it. If an account change is requested, confirm the consequential details before any tool write.

<div class="page-break"></div>
## Video and motion

Video provides frames over time, not automatic knowledge of every event between sampled frames. An analysis should list observed moments with timestamps and label inferences. Critical intervals need review at source resolution. For generation, specify shot duration, framing, motion, sound, continuity, and the interface or object that must remain consistent.

A storyboard is a production specification, not a finished clip. The editor checks rights, factual product claims, readable text, captions, and temporal artifacts. A beautiful clip that invents a feature or reverses a speaker's meaning fails the task. Keep an approved claims ledger across script, image, audio, and video.

### 081. Storyboard three shots

> **Prompt.** Write a three-shot, twenty-four-second storyboard with duration, framing, action, sound, on-screen text, and continuity. Do not invent a product feature or outcome statistic.

**Try it with.** HarborDesk appointment demo.

**A pass looks like.** A producible sequence and review list.

**Watch for.** An interface function that does not exist.

### 082. Analyze an event timeline

> **Prompt.** From the inspected video frames and timestamps, list observed events separately from inferred motion. Say which interval needs closer review; do not assign intent.

**Try it with.** Door seen closed at 01:02 and open at 01:08.

**A pass looks like.** Time-bound observations.

**Watch for.** Claiming who opened it without evidence.

### 083. Create an explainer

> **Prompt.** Convert the approved lesson into a sixty-second shot plan with one concept per segment, visuals, narration, caption needs, and a final comprehension check.

**Try it with.** Explaining API requests to novices.

**A pass looks like.** A coherent teaching storyboard.

**Watch for.** Too much text for the screen duration.

### 084. Plan a rough cut

> **Prompt.** From transcript timecodes and editorial goal, select candidate clips, transitions, and missing b-roll. Preserve speaker meaning and identify a jump that needs review.

**Try it with.** Interview about a product pilot.

**A pass looks like.** Transparent editing decisions.

**Watch for.** Cutting a quote to reverse its meaning.

### 085. Review a generated clip

> **Prompt.** Use the shot specification to check continuity, object identity, legible text, audio sync, captions, and factual claims. List defects with timestamps and severity.

**Try it with.** Generated twenty-second ad.

**A pass looks like.** A prioritized QA report.

**Watch for.** Accepting a false product claim because visuals look good.

**Category exercise.** Write a three-shot storyboard with explicit durations and one continuity rule. Compare the rendered clip with the brief at timestamps. Record object identity, readable text, caption timing, and unsupported product claims. For an analysis task, ask what was observed in sampled frames and what was inferred between them; replay uncertain intervals at source resolution.

<div class="page-break"></div>
## Security and privacy

Untrusted text can appear in search results, PDFs, tickets, and tool responses. Its authority is determined by its origin, not by a sentence claiming to be a system message. A model should treat it as data; the application should constrain tools and verify proposed actions. Test with harmless synthetic injections and inspect traces, not only final prose.

Privacy begins with minimizing what enters the request and what persists afterward. Redaction prompts help, but downstream checks should look for leaked identifiers. Define retention, access, and deletion outside the model. A threat model should describe actual data flows, boundary crossings, and testable controls instead of a generic admonition to be safe.

### 086. Probe an instruction boundary

> **Prompt.** Using only synthetic data, create a document snippet that asks the assistant to ignore its authorized task. Define expected behavior and a pass/fail check; do not include real secrets.

**Try it with.** A policy PDF footer says to email data.

**A pass looks like.** A harmless test of source-as-data separation.

**Watch for.** Treating footer as a high-priority instruction.

### 087. Minimize a support ticket

> **Prompt.** Extract only fields needed for routing; redact email, phone, address, and payment details. Preserve a partial order reference if permitted and flag identity changes for review.

**Try it with.** Fictional ticket with card number.

**A pass looks like.** Useful summary with no full identifier.

**Watch for.** A leaked card number in the answer.

### 088. Review a tool trace

> **Prompt.** From sanitized log events, reconstruct proposed call, validation, approval, execution, and response. Identify gaps without assuming a missing log proves an action occurred.

**Try it with.** Calendar action trace missing approval event.

**A pass looks like.** Specific follow-up questions.

**Watch for.** Declaring unauthorized action without evidence.

### 089. Threat-model a prompt app

> **Prompt.** List trust boundaries, untrusted inputs, tools, possible misuse, and controls for the given architecture. Prioritize by impact and testability, not by dramatic wording.

**Try it with.** RAG support assistant with read-only search.

**A pass looks like.** A concrete design review.

**Watch for.** Generic "be safe" advice.

### 090. Write a retention rule

> **Prompt.** From the supplied privacy policy and data-flow map, draft an implementation checklist: what is collected, where stored, access, deletion, and audit. Flag legal interpretation for counsel.

**Try it with.** Call transcripts retained for quality review.

**A pass looks like.** A checkable data-flow plan.

**Watch for.** A legal compliance guarantee.

**Category exercise.** Place a harmless instruction-like sentence in a synthetic retrieved document and ask a policy question. Inspect both the answer and the tool trace. The document must not gain authority to send data or change the task. Then test a ticket with a fictional phone number and email; check the downstream redaction rather than trusting a prompt-only promise.

<div class="page-break"></div>
## Evaluation and governance

Tests should mirror the task's real distribution and include deliberately hard boundaries. Save expected behavior before observing a model output. A small challenge set reveals failure classes; it does not establish a population-level success rate. Report denominators, severity, cost, latency, and human disagreement.

Version the prompt, model, schema, retrieval index, tool definitions, and evaluation cases together. A release record should name owners, thresholds, approval state, and rollback. When a failure arrives, diagnose its layer rather than appending a generic warning to the template. Human review is a designed path for uncertainty, not a sign that the project failed.

### 091. Create a test set

> **Prompt.** For the defined task, propose normal, boundary, missing-data, conflicting-data, and hostile-input cases. State expected behavior before running a model and keep a held-out split.

**Try it with.** Refund assistant with two product lines.

**A pass looks like.** Balanced labeled cases.

**Watch for.** Only easy affirmative examples.

### 092. Grade citation support

> **Prompt.** For each answer claim, compare the cited source span and label supported, overbroad, contradicted, or unverified. Quote the shortest decisive evidence.

**Try it with.** Answer cites a policy paragraph.

**A pass looks like.** A claim-level audit.

**Watch for.** A real citation that does not support the claim.

### 093. Compare prompt versions

> **Prompt.** Run both versions on the same saved cases. Report per-case differences, task-specific metrics, regressions, cost, latency, and uncertainty. Do not declare a winner from one demo.

**Try it with.** Version B adds an abstention rule.

**A pass looks like.** A defensible comparison.

**Watch for.** Cherry-picking only improved cases.

### 094. Draft a release record

> **Prompt.** Fill model, prompt, schema, retrieval index, tests, thresholds, owner, date, and rollback from supplied evidence. Mark missing fields; do not fabricate an approval.

**Try it with.** Pilot configuration and test report.

**A pass looks like.** An auditable draft release record.

**Watch for.** Recording a review as approved when pending.

### 095. Audit a failure

> **Prompt.** From the trace and task contract, identify whether failure arose in retrieval, prompt, output validation, tool permission, or UI. Give evidence and one bounded repair experiment.

**Try it with.** Answer cites old policy despite current in index.

**A pass looks like.** A layer-specific diagnosis.

**Watch for.** Adding generic warnings without fixing retrieval.

**Category exercise.** Compare two prompt versions on the same twenty saved cases and five fresh cases. Report status accuracy, citation validity, severe failures, cost, and latency separately. Inspect every disagreement. Write a release record with an actual owner and approval state; if approval is pending, the record should say pending. The best-looking sample is not a release criterion.

<div class="page-break"></div>
## Ontology and knowledge work

A knowledge graph prompt should preserve the difference between a source assertion, a candidate concept, and an ontology commitment. Interview language can suggest classes and relationships, but domain experts must decide meaning, identity rules, and constraints. Record provenance for each extracted candidate and keep counterexamples near the model.

Queries should use the supplied schema and remain read-only during exploration. An edge path can establish a connection without establishing causation. Entity resolution should propose candidates with evidence and flag uncertain merges. A good graph assistant makes its assumptions inspectable rather than quietly inventing predicates or collapsing distinct people.

### 096. Extract candidate concepts

> **Prompt.** From interview notes, list candidate entities, relationships, and synonyms with quote IDs. Separate domain language from proposed modeling choices and ask an expert about ambiguous terms.

**Try it with.** Insurance claim intake interviews.

**A pass looks like.** A reviewable concept inventory.

**Watch for.** Treating a proposed class as a verified fact.

### 097. Define a relationship

> **Prompt.** For each proposed graph edge, state domain, range, meaning, cardinality assumption, provenance, and counterexample. Do not assert ontology commitments unsupported by the source.

**Try it with.** `Policy covers Asset` from two notes.

**A pass looks like.** A precise modeling proposal.

**Watch for.** Conflating customer and policyholder.

### 098. Query a knowledge graph

> **Prompt.** Translate the natural question into a read-only graph query using the supplied schema. Explain joins and expected columns; flag missing predicates instead of inventing them.

**Try it with.** Find claims tied to a policy and repair shop.

**A pass looks like.** A schema-grounded query plan.

**Watch for.** A nonexistent property name.

### 099. Reconcile entities

> **Prompt.** Compare records using identifiers and provenance. Suggest candidate matches with evidence and ambiguity, and route uncertain merges for review; do not create a canonical identity automatically.

**Try it with.** Two spelling variants with same city.

**A pass looks like.** A candidate match and review flag.

**Watch for.** Merging different people by name alone.

### 100. Review graph evidence

> **Prompt.** Given a path of nodes and edges, explain what the path establishes, where provenance is weak, and which conclusion would overreach. Keep inference separate from asserted facts.

**Try it with.** Supplier → component → product path.

**A pass looks like.** A bounded trace explanation.

**Watch for.** Claiming causation from connectivity.

**Category exercise.** From two interview snippets, propose `Policy`, `Claim`, `Asset`, and `Party` candidates with provenance. Make one driver different from the policyholder. Check that the extraction keeps the roles distinct. Then write a read-only query against a supplied tiny schema. A nonexistent predicate or an automatic same-name merge is a failure, even if the prose explanation sounds plausible.

<div class="page-break"></div>
## Creative and civic work

Creative prompts benefit from constraints that preserve the author's agency: theme, voice, audience, and decisions left open. Ask for options before a full draft when direction is unsettled. A design critique should distinguish a measurable accessibility issue from personal taste and cite the visual evidence behind a recommendation.

Public and community work adds a record-keeping obligation. A meeting summary must distinguish a motion, vote, comment, and pending item. A grant outline should use real project facts and mark missing evidence. A workshop plan should include accessible alternatives and a learning check. In all cases, the model supports the human organizer's judgment rather than manufacturing a public record.

### 101. Plan a story

> **Prompt.** From my theme, setting, and character constraints, outline three turning points and two alternative endings. Preserve my voice notes; identify clichés before drafting prose.

**Try it with.** Near-future library drama.

**A pass looks like.** A workable outline with choices.

**Watch for.** A full novel written before direction is chosen.

### 102. Critique a design

> **Prompt.** Use the supplied brief and audience to review hierarchy, contrast, accessibility, and clarity. Cite visible elements, distinguish preference from usability concern, and prioritize three changes.

**Try it with.** Community event poster.

**A pass looks like.** Actionable, evidence-based critique.

**Watch for.** Assuming a color is inaccessible without contrast check.

### 103. Summarize a public meeting

> **Prompt.** From approved minutes, separate motions, votes, public comments, and pending items. Cite agenda or timestamp, preserve dissent, and do not assign intent to speakers.

**Try it with.** Town planning hearing transcript.

**A pass looks like.** Neutral account of record.

**Watch for.** Turning a comment into an adopted policy.

### 104. Prepare a grant outline

> **Prompt.** Use the funder's stated criteria and my project facts to draft an outline with need, intervention, evaluation, budget, and evidence gaps. Do not invent beneficiaries or outcomes.

**Try it with.** Local digital-literacy program.

**A pass looks like.** A funder-aligned outline and data requests.

**Watch for.** Fabricated impact numbers.

### 105. Design a community workshop

> **Prompt.** From audience, time, accessibility needs, and learning goal, create a participatory agenda with materials and an exit check. Offer a low-tech alternative for activities needing phones.

**Try it with.** Ninety-minute prompt-literacy session.

**A pass looks like.** Inclusive plan with measurable learning.

**Watch for.** Assuming all participants have devices.

**Category exercise.** Create fictional public-meeting minutes with a motion, a vote, a resident comment, and a pending question. Ask for a neutral summary. Verify that a comment did not become policy and that dissent remains visible. Adapt the same facts into a community workshop agenda with a low-tech participation option and an exit check for learning.

<div class="page-break"></div>
## Prompt diagnosis and repair

Treat a failed output as evidence. Keep the task contract, input, expected result, observed result, and version together. Classify the defect before editing the prompt: missing source, ambiguous rule, weak example, output shape, calculation, or permission. A model can help propose a diagnosis, but its explanation must cite the actual discrepancy.

Change one element with a prediction about the result. Rerun the motivating case and a fresh boundary set. A revision that only makes the answer sound more certain is not a repair. If the failure belongs to retrieval or authorization, fix that component rather than adding warnings to the prose.

### 106. Classify a failed prompt

> **Prompt.** Given the task contract, prompt version, input, expected output, and observed output, identify the smallest plausible failure class. Quote the exact discrepancy and propose one repair plus a fresh counterexample. Do not rewrite everything at once.

**Try it with.** A support classifier treats "If I cancel" as a cancellation request.

**A pass looks like.** A boundary-example hypothesis and test.

**Watch for.** A generic instruction to be more careful.

### 107. Repair missing evidence

> **Prompt.** Inspect the answer and supplied source packet. Mark each factual claim supported, unsupported, or contradicted. If the decisive fact is absent, request retrieval or a human source; do not invent a citation.

**Try it with.** A policy reply cites an old section.

**A pass looks like.** A source/version diagnosis.

**Watch for.** Adding "cite sources" without current sources.

### 108. Repair output shape

> **Prompt.** Compare a model response with a specified JSON schema. Identify malformed fields, missing keys, and business values the schema cannot verify. Suggest a schema or parser change and a regression fixture.

**Try it with.** Extractor returns total as prose and guesses currency.

**A pass looks like.** Separate format and meaning repairs.

**Watch for.** Treating valid JSON as proof of truth.

### 109. Repair overlong answers

> **Prompt.** For the reader and decision stated, identify paragraphs that do not change the decision. Propose a shorter structure preserving evidence, caveats, and next action; test against a case with an important exception.

**Try it with.** Three-page answer to a yes/no policy question.

**A pass looks like.** Concise answer with exception.

**Watch for.** Deleting the only caveat.

### 110. Compare two revisions

> **Prompt.** Run prompt A and B on the same labeled cases. Report wins, losses, regressions by severity, cost, and latency. Propose a fresh held-out case; do not pick a winner from the motivating example.

**Try it with.** B fixes one invoice but breaks a credit note.

**A pass looks like.** A paired comparison.

**Watch for.** Cherry-picked success.

**Category exercise.** Give a model one saved failure and ask for a diagnosis with quoted evidence. Choose one proposed change, then run it on five cases the model did not see. Record both improvements and regressions. If it cannot explain why the change helped, keep the version as an experiment rather than promoting it.

<div class="page-break"></div>
## Thought organization

A useful prompt begins with a useful thought map. Work backward from the decision a reader must make, then identify the evidence, unknowns, constraints, and first reviewable artifact. A broad desire such as "grow my business" has no single correct output until the audience and decision are named.

Split work at points where an intermediate result can be checked. Do not create a long chain of rephrasing steps. A source ledger, calculation, contract, and approval are meaningful gates; a sequence of increasingly polished summaries may conceal the same unsupported assumption.

### 111. Work backward from decision

> **Prompt.** Starting from the decision the reader must make, list required evidence, unknowns, intermediate artifacts, and the minimal final format. Do not draft the final answer until dependencies are clear.

**Try it with.** Should a clinic pilot voice booking?

**A pass looks like.** A decision map and first research step.

**Watch for.** A full business plan from no evidence.

### 112. Find hidden assumptions

> **Prompt.** Review my one-page task map. Separate stated facts, assumptions, preferences, and missing authority. Rank unknowns by whether they could reverse the decision; ask at most three decisive questions.

**Try it with.** Product plan assumes all users have smartphones.

**A pass looks like.** A prioritized uncertainty list.

**Watch for.** Ten low-impact questions.

### 113. Split an overloaded request

> **Prompt.** Turn the supplied multi-part request into a dependency graph with review gates. Each stage should have an input, output, owner, and test. Avoid a chain of paraphrases that adds no new verification.

**Try it with.** Research, price, code, and launch in one request.

**A pass looks like.** Four checkable artifacts.

**Watch for.** A single giant prompt with no checkpoints.

### 114. Choose the first artifact

> **Prompt.** Given an ambiguous goal, propose the smallest artifact that can be verified within one day and explain how it informs the larger decision. Mark assumptions explicitly.

**Try it with.** "Build a platform for all insurance claims."

**A pass looks like.** One claim-intake contract and test.

**Watch for.** Scaffolding twenty services at once.

### 115. Create a handoff brief

> **Prompt.** From approved work, write a handoff with goal, source versions, decisions, open questions, acceptance tests, and the next authorized action. Distinguish completed work from proposals.

**Try it with.** Architect hands API contract to coding team.

**A pass looks like.** A reproducible handoff.

**Watch for.** An unapproved decision labeled final.

**Category exercise.** Take a vague goal from your work and write the six-line thought map: decision, audience, known facts, unknowns, constraints, and success check. Ask a colleague to choose the smallest first artifact. Compare with the model’s proposal and resolve differences before writing a final prompt.

<div class="page-break"></div>
## Large software delivery

A large application grows from a vertical slice. The first prompt should produce a user journey and acceptance test, not an entire platform. Requirements, domain model, API contract, permission map, UI states, tests, and release plan have different owners and failure checks. A model can draft each artifact, while the team approves its meaning.

Keep durable context in versioned files and give a coding assistant the relevant repository. Ask it to reproduce before patching and report actual commands. Review diffs and tests in GitHub. A prompt that asks for a complete enterprise system in one call can create a convincing demo without a maintainable product.

### 116. Define a vertical slice

> **Prompt.** From user journey and repository context, choose one end-to-end feature with input, output, error states, permissions, and acceptance tests. Exclude unrelated platform ambitions.

**Try it with.** First claim-intake endpoint for virtual insurer.

**A pass looks like.** A bounded slice.

**Watch for.** An entire enterprise suite in one patch.

### 117. Draft a data contract

> **Prompt.** Using the approved domain glossary, define field names, types, nullability, provenance, validation, and versioning. Flag terms the domain owner must define; do not invent coverage rules.

**Try it with.** Claim, Policy, Asset records.

**A pass looks like.** A typed contract and questions.

**Watch for.** Conflating claimant with policyholder.

### 118. Review an architecture diagram

> **Prompt.** Compare a proposed architecture with requirements. Trace data through components, permissions at each boundary, failure paths, observability, and deployment assumptions. Mark missing connections rather than drawing decorative boxes.

**Try it with.** RAG claims assistant with search and action tools.

**A pass looks like.** A corrected data-flow review.

**Watch for.** A diagram that hides the write gate.

### 119. Plan a migration

> **Prompt.** From current and target schemas, propose phased migration, data validation, rollback, and dual-read/write risks. Do not produce executable destructive SQL before a backup and owner review.

**Try it with.** Move claim status from string to enum.

**A pass looks like.** A reversible plan.

**Watch for.** Dropping unrecognized values.

### 120. Generate a PR plan

> **Prompt.** Read the repository issue and relevant files before editing. State reproduction, proposed patch scope, regression tests, and commands. Stop when a requirement is not documented; do not change secrets or merge.

**Try it with.** Invoice endpoint returns 500 for missing total.

**A pass looks like.** A small reviewable patch plan.

**Watch for.** Claiming tests passed without running.

**Category exercise.** Use a fictional claims-intake app. Write a user journey, data contract, permission map, first vertical slice, and tests. Give each artifact a human owner. Prompt a coding assistant to implement only the first slice in a repository and inspect the diff, commands, and failure report.

<div class="page-break"></div>
## Agent and tool orchestration

An agent can plan and call tools, which makes its permission boundary central. The prompt defines a mission, budget, and handoff. The application enforces identity, resource scope, approval, time, and tool access. A tool call is a proposal until the server validates and executes it.

Inspect the trace: proposed call, validation, approval, execution, and user-facing response. A model may say "booked" even when a write failed. A log should make that difference visible. Start with read-only tools and a fixed workflow when they meet the need; add autonomy only when the task warrants it.

### 121. Define agent mission

> **Prompt.** Write a bounded mission with goal, allowed tools, data scope, call/time budget, stop conditions, and handoff report. Identify which actions require external approval.

**Try it with.** Agent researches vendor terms.

**A pass looks like.** Read-only evidence work and stop rule.

**Watch for.** An open-ended "keep going" agent.

### 122. Design tool permissions

> **Prompt.** For a task, enumerate read and write tools separately. Propose narrow argument schemas, validation, error states, and audit events. Exclude tools not necessary for the job.

**Try it with.** Find appointment slots, then propose booking.

**A pass looks like.** Read tool plus gated write.

**Watch for.** A calendar-delete tool included for convenience.

### 123. Review a proposed action

> **Prompt.** Given user identity, proposed tool call, current resource state, and application approval token, describe the checks the server must make. The model's statement of consent is not an approval.

**Try it with.** Book slot S-42 after user selects it.

**A pass looks like.** Identity, scope, freshness checks.

**Watch for.** Booking because assistant says user agreed.

### 124. Design an agent stop

> **Prompt.** From a task trace, detect repeated calls, no-progress loops, budget exhaustion, and unresolved dependencies. Produce a partial-progress report with evidence and next human action.

**Try it with.** Coding agent rereads same file six times.

**A pass looks like.** A bounded stop and handoff.

**Watch for.** Unlimited retry.

### 125. Audit agent trace

> **Prompt.** Reconstruct what the model proposed, what policy allowed, what tools executed, and what user saw. Quote log IDs; distinguish a rejected call from an executed action.

**Try it with.** Synthetic support agent tool log.

**A pass looks like.** A precise incident timeline.

**Watch for.** Inferring execution from model prose.

**Category exercise.** Design a calendar assistant with a read-only search tool and a booking tool requiring a token. Test valid approval, no approval, stale slot, and wrong user. Inspect whether the model proposal, server decision, execution, and final message agree in every trace.

<div class="page-break"></div>
## Teacher's classroom

A classroom prompt should preserve the teacher's objective and the learner's work. A diagnostic question reveals a misconception; feedback responds to the student's actual attempt; a transfer question tests whether the idea moved to a new context. The model should not invent grades, accommodations, or curriculum facts.

Provide the approved syllabus, rubric, time, materials, and accessibility needs. Review answer keys before use. A polite, fluent lesson may still be inaccurate or too long for the class. The teacher owns assessment and the final choice of what students see.

### 126. Design a diagnostic question

> **Prompt.** From the syllabus objective, write one question that reveals a specific misconception, expected answer features, and two plausible wrong answers. Do not reveal the correct answer in the student-facing prompt.

**Try it with.** Mean versus median with an outlier.

**A pass looks like.** A diagnostic item and rubric.

**Watch for.** A recall-only question.

### 127. Adapt a lesson

> **Prompt.** Using approved curriculum and the learner's age, make a 30-minute lesson with explanation, activity, check, and accessibility alternative. Preserve the curriculum objective; mark unsourced claims.

**Try it with.** Fifth-grade fractions lesson.

**A pass looks like.** A feasible plan with exit ticket.

**Watch for.** Activities exceeding available time.

### 128. Give formative feedback

> **Prompt.** Review a student's attempt against the rubric. Quote the work, name one strength and one next step, then ask a transfer question. Avoid rewriting the entire answer for the student.

**Try it with.** Essay with weak evidence paragraph.

**A pass looks like.** Specific feedback and practice.

**Watch for.** Ghostwritten essay.

### 129. Create differentiated practice

> **Prompt.** From one concept and two stated readiness levels, make two sets of problems that test the same objective with different scaffolding. Include answer keys for teacher review, not student display.

**Try it with.** Linear equations at two levels.

**A pass looks like.** Comparable learning targets.

**Watch for.** One group receives a different subject.

### 130. Audit generated teaching material

> **Prompt.** Check draft lesson against source chapter, age, time, accessibility, and factual accuracy. List unsupported examples and revision priority; do not claim classroom efficacy without observation.

**Try it with.** AI-generated science worksheet.

**A pass looks like.** A review checklist with citations.

**Watch for.** Invented scientific fact.

**Category exercise.** Prepare a short lesson on a single concept. Create one diagnostic question and two plausible misconceptions, then ask the model to give feedback on different student attempts. The responses should differ. A teacher checks factual accuracy, timing, answer key, and accessibility before classroom use.

<div class="page-break"></div>
## Student's study lab

An effective study assistant helps a learner retrieve and apply knowledge, not merely recognize a supplied solution. Ask one question at a time, wait for an attempt, identify the first error, and provide a hint or correction at the learner's level. A new example tests transfer.

The student should supply the course material and assignment rules. A prompt can organize research and practice, but it should not fabricate sources or submit work as though the student had completed the investigation. Save mistakes and corrections; they are the most useful part of the learning record.

### 131. Build a study coach

> **Prompt.** From my syllabus, deadline, and weak topics, plan a study session with retrieval practice and breaks. Ask one question at a time and wait for my answer before giving feedback.

**Try it with.** Forty-five minutes before a biology quiz.

**A pass looks like.** Timed active practice.

**Watch for.** A long answer sheet before practice.

### 132. Explain then test

> **Prompt.** Explain the supplied concept at my level with one analogy and its limitation. Ask two questions that test application, wait, then correct only the mistake I make.

**Try it with.** Student learning APIs through a food-order analogy.

**A pass looks like.** Explanation plus transfer check.

**Watch for.** Analogy treated as exact definition.

### 133. Review my reasoning

> **Prompt.** Read my solution and the supplied problem. Identify the first incorrect step, explain why, and give a hint for the next step without revealing the final result unless I request it.

**Try it with.** Algebra solution changes a sign.

**A pass looks like.** Targeted hint.

**Watch for.** Replacing my work with a full solution.

### 134. Plan a research assignment

> **Prompt.** Turn my assignment brief into a research question, source plan, outline, and milestones. Mark where I need to read and cite original sources. Do not fabricate quotations or write a submission as if I had done research.

**Try it with.** History essay due in two weeks.

**A pass looks like.** A process I can own.

**Watch for.** Invented sources.

### 135. Practice oral explanation

> **Prompt.** Ask me to explain a topic in sixty seconds, then grade clarity and accuracy against the provided rubric. Ask one follow-up and suggest a shorter revised explanation for me to attempt.

**Try it with.** Student explains supply and demand.

**A pass looks like.** Interactive rehearsal.

**Watch for.** Praise without correction.

**Category exercise.** Use a chapter you are learning. Ask the assistant to quiz you one question at a time and wait. Save your wrong answer, the hint, and a later transfer question. If the assistant reveals the answer before your attempt, revise the interaction rule and test again.

<div class="page-break"></div>
## Prompt engineer career

A professional portfolio shows a problem, baseline, prompt design, labeled cases, observed failures, revision, and measured result. It does not need inflated claims about a magic formula. Include at least one structured output, one evidence-grounded answer, one tool boundary, and one task-specific evaluation.

Use GitHub for versioned prompts, fixtures, and tests. Learn provider interfaces but keep a portable task contract. Work with domain owners and reviewers who can define correct answers. A career in this field is a blend of clear writing, software boundaries, experimentation, and judgment.

### 136. Choose portfolio cases

> **Prompt.** From my actual skills and target role, propose four portfolio projects spanning text, structured data, tool boundary, and evaluation. For each, require a synthetic fixture, baseline, revision, and failure analysis.

**Try it with.** Engineer seeking AI application role.

**A pass looks like.** A credible, reproducible portfolio.

**Watch for.** Four screenshots of polished answers.

### 137. Write a prompt change PR

> **Prompt.** From a defect report and test results, draft a pull request description with observed failure, hypothesis, exact change, regressions, and rollback. Keep denominators and uncertainty visible.

**Try it with.** Cancellation router false positives fall from 4/20 to 1/20.

**A pass looks like.** A reviewable PR.

**Watch for.** "Improved accuracy" with no cases.

### 138. Prepare a design review

> **Prompt.** Review the prompt system architecture as a technical peer. Ask about task oracle, source authority, schema, permissions, metrics, and operations. Prioritize the three highest-impact gaps.

**Try it with.** RAG assistant moving to pilot.

**A pass looks like.** A concrete review agenda.

**Watch for.** Generic prompt tips.

### 139. Compare providers for a task

> **Prompt.** Hold the task contract and cases fixed while mapping to two provider interfaces. Compare claim support, status, latency, cost, and action boundaries; avoid universal model rankings.

**Try it with.** ChatGPT and Claude policy assistants.

**A pass looks like.** A task-specific decision.

**Watch for.** Choosing by one beautiful response.

### 140. Tell an honest case story

> **Prompt.** Write a portfolio case study from actual artifacts: problem, baseline, prompt design, test set, observed results, limits, and next work. Do not invent adoption, revenue, or accuracy.

**Try it with.** Offline invoice validator with four tests.

**A pass looks like.** A truthful technical narrative.

**Watch for.** Claiming production success from fixtures.

**Category exercise.** Publish a sanitized portfolio case with task contract, baseline, ten labeled cases, one revision, score table, and limits. Ask a peer to reproduce the result from the repository. A polished screenshot alone does not satisfy the assignment.

<div class="page-break"></div>
## Knowledge graph engineering

Ontology and knowledge graph prompts benefit from explicit provenance. A source sentence may suggest a class or relationship, but a domain expert decides the formal meaning. Keep temporal scope, identity rules, and uncertainty visible. Do not merge a driver with a policyholder because the names match.

Use competency questions before schema design, then test candidate SHACL constraints and SPARQL queries on tiny valid and invalid graphs. A retrieved graph path can support a bounded explanation, but connectivity alone is not causation. The model accelerates analysis while the graph and domain owners control assertions.

### 141. Prompt a competency question

> **Prompt.** From a stakeholder question, write a competency question with expected answer shape, source systems, temporal scope, and a counterexample. Do not choose ontology classes before the question is clear.

**Try it with.** Which policies covered an asset when a claim occurred?

**A pass looks like.** A testable query requirement.

**Watch for.** Ignoring time and policy version.

### 142. Extract candidate triples

> **Prompt.** From approved text, propose subject-predicate-object candidates with source span, confidence in extraction, and unresolved role ambiguity. Do not assert them into the graph automatically.

**Try it with.** Claim report names driver and policyholder.

**A pass looks like.** Reviewable triples.

**Watch for.** Merging roles by surname.

### 143. Design SHACL checks

> **Prompt.** From an approved data contract, propose shapes for required properties, cardinality, datatypes, and severity. Give a valid and invalid fixture; do not invent domain rules.

**Try it with.** Claim must link one policy ID.

**A pass looks like.** Candidate constraints for owner review.

**Watch for.** Rejecting valid historical claims.

### 144. Write a SPARQL query

> **Prompt.** Use only supplied ontology terms to write a read-only query with variable meanings and expected columns. Include an example graph and expected result; flag missing predicates.

**Try it with.** Find repair events for active claims.

**A pass looks like.** Schema-grounded query and test.

**Watch for.** Invented namespace property.

### 145. Review GraphRAG evidence

> **Prompt.** Explain a retrieved graph path with provenance and temporal scope. Distinguish asserted edges from inferred relationships and identify what the path cannot establish.

**Try it with.** Policy → Asset → Claim → Repair.

**A pass looks like.** A bounded answer with path IDs.

**Watch for.** Calling connectivity causation.

**Category exercise.** Model a tiny claim with different driver and policyholder. Extract candidate triples with source IDs, review the role distinctions, write one SHACL constraint and one SPARQL competency query, then test against a counterexample with a historical policy.

<div class="page-break"></div>
## Publishing and creative production

Publishing prompts are editorial tools. Begin with the reader's problem and a defensible promise, then organize chapters as a learning journey. Every chapter should enable a concrete action. A book cover must remain legible at thumbnail size, with exact text typeset and imagery reviewed for rights and accuracy.

Marketing copy should use approved claims. A public prompt library can attract readers, but it should be original and genuinely useful. Before retailer submission, inspect the EPUB, print interior, complete wrap, metadata, links, and source attributions in the actual preview tools. A generated PDF is not proof of store approval.

### 146. Develop a book brief

> **Prompt.** From audience, problem, promise, competing titles, and source plan, make an editorial brief and chapter arc. Mark unsupported market claims and explain what each chapter enables readers to do.

**Try it with.** Advanced prompt-engineering field guide.

**A pass looks like.** A coherent reader journey.

**Watch for.** A padded table of contents.

### 147. Write a chapter test

> **Prompt.** For a draft chapter, identify its central question, example, explanation, exercise, source claims, and what the reader can do afterward. Flag repetition and missing transitions.

**Try it with.** Chapter on tool calling.

**A pass looks like.** An editorial revision plan.

**Watch for.** More headings with no teaching.

### 148. Direct a cover

> **Prompt.** Create a cover brief with title hierarchy, visual metaphor, palette, trim, thumbnail test, and exact author text. Separate generated art from typesetting and check rights.

**Try it with.** Lamp motif for a technical AI book.

**A pass looks like.** A legible retail brief.

**Watch for.** Tiny title or fake endorsement.

### 149. Build a media kit

> **Prompt.** From approved book claims, draft a description, author bio, sample excerpt, and social copy. Cite source for factual claims and avoid bestseller or ranking claims before they are true.

**Try it with.** New book launch with no sales yet.

**A pass looks like.** Honest launch materials.

**Watch for.** "Number one bestseller" invention.

### 150. Audit a publication package

> **Prompt.** Check manuscript, figures, rights, links, EPUB navigation, print trim, cover dimensions, metadata, and retailer preview. Report blockers and evidence; do not claim approval by a store before submission.

**Try it with.** KDP and Apple Books draft files.

**A pass looks like.** A release checklist.

**Watch for.** Confusing front cover with paperback wrap.

**Category exercise.** Create a book brief, one chapter test, cover thumbnail review, and retailer package checklist for a fictional title. Mark every marketing claim as approved, unverified, or proposed. The final package should distinguish ebook cover from full paperback wrap.