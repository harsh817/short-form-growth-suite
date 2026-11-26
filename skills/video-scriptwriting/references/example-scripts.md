# Good and bad examples by format

These twenty original teaching pairs illustrate the [format matrix](formats.md). Treat scenarios, numbers, and first-person lines as demonstration copy unless the user supplies the underlying experience. The [worked example analyses](worked-examples.md) identify produced scripts and instructor revisions separately.

## A full line-by-line example

**Brief** — One narrator and two synthetic screenshots. A software buyer can see twelve successful payments, while the fulfillment report shows eleven orders. The viewer needs to understand what to check at sign-off.

| Spoken line | What it adds | Visual |
|---|---|---|
| “The test report said all twelve orders were paid.” | Establishes the subject through one physical record. | Hold on 12 paid in the synthetic payment report. |
| “The warehouse could only find eleven.” | Gives the viewer a specific question. Which order went missing, and where? | Bring up the fulfillment report and highlight 11. |
| “Watch order 84.” | Gives the eye one thing to follow. | Isolate the same ID in both panels. |
| “It’s here in payments.” | Establishes what the passing test actually saw. | Highlight order 84 on the paid list. |
| “The test stopped here.” | Makes the missed responsibility causal. | Stop the pointer at the payment response. |
| “The next box is where the warehouse gets the order.” | Translates the handoff into a visible action. | Move the pointer to the empty fulfillment row. |
| “Add one check. Does order 84 appear in both places?” | Gives a concrete action and closes the question. | Put the records side by side, then hold on the missing row. |

**Weak first-to-last read** — “This is a great example of why end-to-end testing matters. We ran our tests. The dashboard was green. Then we found an issue and improved our coverage.”

**Edit decision** — Start with the twelve and eleven. Remove the overview, keep a single order ID, and put the first demonstration at the exact line the test stopped. The closing question earns its place because the audience now knows where to look.

## 1. Breakdown / Explainer

**Brief** — An illustrated Othello experiment with one fixed move list and real before-and-after predictions.

**Weak draft** — A GPT model understood the game. Then the researchers changed its internal state.

**Better draft** — The team fed the model the same moves twice. Halfway through the second run, they changed the numbers that told it which color was on E6. One white disc registered as black. The move list stayed put. The predictions changed to fit the edited board.

**Why the edit works** — Show the edit and the response. The weak draft uses an undefined term where a visible change should be. Limit the result to the studied model.

## 2. Case Study

**Brief** — A simulated release team has a before report, a missed handoff, and a corrected fixture.

**Weak draft** — One QA team improved release quality with a better process. Here are three things they did.

**Better draft** — In this mock release, all twelve refund checks passed. The ledger showed eleven refunds. The report was counting API responses. The team added one check in the ledger, and the same test run flagged the missing refund.

**Why the edit works** — Anchor the observed shift in a baseline, explanation, and corrected result. Preserve the simulation label.

## 3. Problem / Solution

**Brief** — An intermittent pipe noise with recordings and a mock maintenance request.

**Weak draft** — If your apartment is noisy, document everything and send it to maintenance.

**Better draft** — The pipe went quiet when maintenance arrived. I set three recordings side by side and saw the knock started just after the heat came on. I sent the clips with one line. Can we check during the morning heat cycle?

**Why the edit works** — The stronger version gives a specific problem, a usable solution, and the consequence of the evidence.

## 4. Common Mistake / Trap

**Brief** — A synthetic retries report and an alternative output.

**Weak draft** — Stop running flaky tests. It is ruining QA.

**Better draft** — A retry can turn the dashboard green and erase the first failure. Here are three runs that passed on retry. In the summary, all three look ordinary. Keep the first result beside the final result. Now you can see which test keeps needing a second try.

**Why the edit works** — Show the trap and why it recurs before giving a concrete correction.

## 5. Tutorial

**Brief** — A demonstrable method for recording one run result in a table.

**Weak draft** — I’ll show you how to level up your test reports fast.

**Better draft** — Here’s a result row that shows a retry. Write the run ID first. Put the first result and final result in separate columns. Count attempts in the last column. This one reads failed, passed, two attempts. You can see both events in one row.

**Why the edit works** — Show the result early, include every necessary step, and end with a readable output.

## 6. Listicle

**Brief** — Three distinct fields for a release handoff card.

**Weak draft** — Three release checks: run the tests, check them carefully, and make sure they passed.

**Better draft** — Put three things on your release card. First, the customer action you need to protect. Second, the evidence that proves it worked. Third, the person who makes the call if the evidence is missing. For checkout, that could be a paid order, a matching confirmation event, and the release lead.

**Why the edit works** — Each item does a different job. Deliver the exact promised count.

## 7. Scenario

**Brief** — A fictional Mars map, a source of air, and one time constraint.

**Weak draft** — Imagine living on Mars. Everything would be different.

**Better draft** — You have nine minutes of air. Home is seven minutes away. The shortcut goes uphill, and your last climb used more air than you have now. Take the western road. Home is twelve minutes that way, and a pressurized work shed is five.

**Why the edit works** — Establish constraints before choosing a response. Show the route and shelter as fictional evidence.

## 8. A vs B Comparison

**Brief** — Two incident reports and one decision criterion.

**Weak draft** — Report A and Report B are great. I like B because it looks better.

**Better draft** — Both reports say the payment went through. Assume you’re deciding whether a customer got their order. Report A shows the payment code. Report B shows the order ID in the confirmation event. For that decision, give me B.

**Why the edit works** — State the comparison criterion and demonstrate why the verdict follows.

## 9. Q&A

**Brief** — A recurring viewer question and an observable workflow example.

**Weak draft** — Can QA catch everything? It depends.

**Better draft** — What does a passing refund test prove? Start by looking at its last check. If that check is the response code, you know the API accepted the request. If the job depends on the ledger, look for the same refund ID there as well.

**Why the edit works** — Give the smallest clear question, answer it early, then show where the answer changes the decision.

## 10. Ranking / Rating

**Brief** — Three demo angles judged by what a phone viewer can read.

**Weak draft** — Here are my top three setups. Wide shot is C tier because I said so.

**Better draft** — I’m ranking these by one rule: can you read the error on a phone? Wide shot goes last. You can see the room, but the message is tiny. Screen recording comes second. Both panels compete for your eye. Tight crop wins. The error and the button that caused it fit in one frame.

**Why the edit works** — Define the scale and apply it consistently.

## 11. Levels

**Brief** — An escalating breakdown of release evidence with three distinct signals.

**Weak draft** — Level one is testing. Level two is more testing. Level three is a lot of testing.

**Better draft** — Level one: the API accepted the refund. Level two: the ledger shows that refund ID. Level three: both records match before Finance closes the books. Each step answers a question the previous step left open.

**Why the edit works** — Every level changes the capability or evidence, not just the quantity.

## 12. Reaction

**Brief** — A supplied, usable clip of a green dashboard and an original observation.

**Weak draft** — Wow. That’s crazy. Look at that dashboard.

**Better draft** — Freeze on the green tile. It says last attempt. Now watch the run history underneath it. The first two attempts failed. The tile is accurate, and it leaves out the information I need to decide whether the failure is recurring.

**Why the edit works** — Show the relevant clip moment before reacting. Original commentary adds a precise interpretation.

## 13. Skit / Humor

**Brief** — A requested two-character skit about an unlabeled patch.

**Weak draft** — Engineer: I fixed it. Reviewer: Very funny. End.

**Better draft** — Engineer: I fixed your checkout bug. Reviewer: What changed? Engineer: I renamed it ‘expected behavior.’ Reviewer turns the monitor toward camera. The checkout button says ‘Maybe.’

**Why the edit works** — The exchange escalates the same problem. The last image completes the joke. Use dialogue because the requested mode supports it.

## 14. Hero’s Journey

**Brief** — A fictional creator used an impractical prop and found an effective alternative.

**Weak draft** — I wanted to make videos. I worked hard. Then I got good at it.

**Better draft** — I tried to show the missing refund on a full dashboard. On my phone, it was a dot. I filmed it again with larger captions. You could read the captions and still miss the refund. So I printed two cards. The first said ‘API passed.’ The second was blank. Everyone who watched the test cut pointed to the blank card.

**Why the edit works** — Show failed attempts, the changed approach, and a visible after. Use real reactions only when available.

## 15. Personal Learning / Epiphany

**Brief** — A first-person fictional lesson from a repeated work habit.

**Weak draft** — I learned to be more intentional and it changed my whole workflow.

**Better draft** — I kept scrubbing back to fix the same pause. The line itself was doing two jobs. I trimmed it to ‘The ledger was blank’ and let the picture explain where to look. Next time I edited the sentence before touching the timeline.

**Why the edit works** — A small, specific discovery motivates a different behavior.

## 16. Day in the Life

**Brief** — A fictional editor has one hour and a missing proof shot.

**Weak draft** — I woke up, checked email, edited, and went to bed.

**Better draft** — I had one hour to finish the cut and one missing shot. I printed the two mock report cards before I opened the editor. While the kettle boiled, I filmed the blank ledger row. Back at the desk, that four-second shot replaced half a paragraph of narration.

**Why the edit works** — Let today's objective and constraint select the routine beats.

## 17. Personal Update

**Brief** — A fictional creator changes the publishing cadence with a specific reason.

**Weak draft** — Quick update, some exciting changes are coming soon.

**Better draft** — I’m moving the teardown series to Fridays. The proof clips take longer to get than the recording, and last week I cut the one shot that explained the whole problem. Friday gives me a day to check the footage before I post.

**Why the edit works** — Lead with the actual change. Explain the tension and why this decision addresses it.

## 18. About Me

**Brief** — A fictional QA practitioner recalls a specific formative moment.

**Weak draft** — Ever since I was young I’ve been passionate about quality.

**Better draft** — I used to bring a page full of green checks to release review. One day the support lead asked if a customer could get a refund. I had twenty passing tests and no answer. That’s why my reviews start with a customer workflow now.

**Why the edit works** — Show the change in a concrete moment and connect it to the current work.

## 19. Episode Series / Social Show

**Brief** — One episode in an invented Mars colony, with an alarm and a repeated experiment.

**Weak draft** — Welcome back to episode five. Today something big happens.

**Better draft** — Today on the colony, we’re finding out why the greenhouse alarm never reaches the bunks. We play it at noon. At the far end of the corridor, nobody looks up. Move the speaker outside the greenhouse and try again. This time, six doors open.

**Why the edit works** — Declare the episode mission and give it a self-contained result even inside a series.

## 20. Challenge

**Brief** — A creator has fifteen minutes, cardboard props, and one deliverable.

**Weak draft** — I gave myself fifteen minutes to be productive. Let’s go.

**Better draft** — I gave myself fifteen minutes to explain a missing refund with two pieces of cardboard. At minute five, I had a full flowchart nobody could read. I threw it out and wrote ‘API’ on one card, ‘ledger’ on the other. At fifteen minutes the first card was green and the second was still blank. That was the whole point.

**Why the edit works** — Name the constraint, show an obstacle that threatens the result, and show the outcome.
