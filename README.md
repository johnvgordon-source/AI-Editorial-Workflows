# Research-to-publication with human editorial review

**Portfolio project by John Gordon | Expat Choice / AI-enabled commercial strategy**

## Status
Documented editorial practice; sample workflow is a prototype, not a production integration.

This public reference is a newly prepared, simplified example of the approach. It is not copied from a private production repository and does not establish a historical deployment or commercial outcome. Example records are fictional.

## Business purpose
Keep first-hand reporting authentic while improving repeatable editorial delivery.

## Reference architecture
```mermaid
flowchart TD
    S0["Brief"] --> S1
    S1["interview"] --> S2
    S2["source register"] --> S3
    S3["assisted draft"] --> S4
    S4["fact check"] --> S5
    S5["human sign-off"] --> S6
    S6["publication"] --> S7
    S7["reuse"]
```

## Workflow and practical example
Brief, interview, source register, assisted draft, fact check, human sign-off, publication, reuse.

Run the dependency-free Python example:
```sh
python3 demo.py
```
Reject incomplete source attribution or unapproved AI-assisted drafts. The script includes basic assertions using synthetic records and has no network or account dependencies.

## Measurement
Track editorial rework, approval turnaround, attribution completeness and corrections.

## Next milestone
Run a synthetic article through each gate and measure turnaround without compromising quality.

## Privacy and ownership
No credentials, customer records, private prompts, production configuration or proprietary scoring rules are included. This is public-facing portfolio documentation; no licence to private intellectual property is granted.

## Related professional work
- [Expat Choice](https://www.expatchoice.asia/)
- [Authority Hub Partnerships](https://www.expatchoice.asia/lifestyle/news/authorityhubpartnerships)

The linked public material is provided for context; this example is not evidence that the code runs on the live website.

## Explore the complete portfolio

[Explore John Gordon’s 22-project portfolio map ↗](PORTFOLIO.md)
