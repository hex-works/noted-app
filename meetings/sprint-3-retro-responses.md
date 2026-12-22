# Sprint 3 retrospective: team responses

Answers to the three retro questions, collected with the Sprint 3 wrap-up web form (Dec 17–18) instead of a meeting. Aaron's and Jae's answers were sent on WhatsApp and copied into the form by Varuzhan. Answers are in each person's own words.

1. What went well?
2. What didn't go well?
3. How can we improve?

## Daniel Abalusi, Dec 17

1. **Went well:** We met the sprint goal early and had time to start PDF export. I was able to test exports for both a short piece and a longer score that needed multiple pages.
2. **Didn't go well:** I missed that the PDF renderer was still forcing treble clef. The export worked in my initial tests, but I hadn’t checked it alongside the new clef work.
3. **Improve:** When two PRs touch the same part of the app, let’s call out the dependency early and test them together before merging. For the renderer, that means checking that the editor and PDF show the same clef for the same piece.

## Varuzhan Shahidzadeh, Dec 17

1. **Went well:** We finished tasks ahead of schedule and were able to pull more tasks in.
2. **Didn't go well:** I missed 2 stand ups, some comments/changes took too long to get resolved and some PR's were made with the wrong naming conventions.
3. **Improve:** Use forms for retro's, meet if possible. That way no missing stand ups. Address issues with PR's early.

## Beijia Gu (Jae), Dec 18

1. **Went well:** fixed the indentation in add_note and removed the duplicate clef range text in the note editor.
2. **Didn't go well:** (no answer)
3. **Improve:** I think we could start PR reviews a little earlier and include a quick note on how to test each change. That would give us time to make fixes before the sprint end

## Yalei Xu (Aaron), Dec 18

1. **Went well:** I became more comfortable with GitHub, Jira, automated testing, and code reviews. I completed the note-selection fix, mobile layout improvements, and code cleanups. I also gained more experience writing tests for different clefs.
2. **Didn't go well:** Some task dependencies delayed final testing. I also learned that passing automated tests does not necessarily mean that all acceptance criteria have been met. Code reviews are equally important.
3. **Improve:** I think we should identify task dependencies earlier, keep our branches updated, and submit PRs earlier to allow enough time for testing and review.

## Common themes

- Call out dependencies between tasks and PRs early (Daniel, Aaron).
- Start and finish PR reviews sooner (Jae, Aaron, Varuzhan).

## Sprint 4 picks from the form

- Varuzhan: Share a composition (`NTT-19`)
- Daniel: Facade (`NTT-136`) and Retry (`NTT-141`), about 8 hours a week
- Jae: follow-ups and Strategy; took Strategy (`NTT-135`)
- Aaron: follow-ups and Strategy, plus testing and UI fixes, about 4 hours a week; took the follow-ups (`NTT-131` to `NTT-134`)

Sprint 3 closed Dec 22 with 13 of 13 items done. Sprint 4 runs Dec 22 – Jan 19.
