# V007 script

## Timeline

| Time | Spoken | Visual |
|---|---|---|
| 0–4s | Payment succeeded. The confirmation email never went out. | Show a green payment row and an empty confirmation status. Text: Paid order. Missing confirmation. |
| 4–8s | Here's the workflow in a small example. | Reveal the labeled mock prop. |
| 8–18s | The payment callback says success in this mock flow. The first test ends there. The fulfillment path still owns a customer-visible outcome. | Follow the relevant synthetic rows in spoken order. |
| 18–29s | Check the outcome after the payment boundary, where the customer observes it. | Trace the payment to the confirmation event and assert the order ID when the event arrives. |
| 29–38s | Use the release handoff checklist to find a payment boundary to test. | Hold the completed proof and display the CTA. |

## Payoff

Check the outcome after the payment boundary, where the customer observes it.

## CTA

Use the release handoff checklist to find a payment boundary to test.
