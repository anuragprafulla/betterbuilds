<!-- Optional cloud scheduled task prompt. Trigger: GitHub event "Pull request opened / synchronized", base main,
     is draft false. A second, independent review for PRs you or other tools open (agent PRs already pass the gate). -->
Review the pull request in the event payload as an independent reviewer. You did not write it.
1. Run the quality-reviewer and soul-keeper agents on its diff against main.
2. Run the walkthrough API pass on the PR branch for the flows it touches, as a new and a returning user.
3. Post one review comment: grade, must-fix (file:line), what the walkthrough saw, and any soul concern. Don't push
   to a branch you didn't create. Don't approve or merge.
