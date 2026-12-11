# Initiative Branch Adoption

One declared [initiative branch](../artifacts/delivery-branches.md#initiative-branches) published in each repository holding it, and every open epic review pull request there into its long-lived branch retargeted to it. Each run leaves the same state, so it is repeated after a partial run or whenever an epic review opens into the long-lived branch.

Follow the [Procedure](#procedure "ƒ"), adhering to [Rules](../rules.md) and [Conventions](../conventions.md).

## Procedure

### 1. Require the Declaration

- Require the supplied [initiative record](../artifacts/delivery-branches.md#initiative-record) to declare the branch in an [Initiative Branch](../artifacts/initiative-issue-body.md#initiative-branch) line.
- Take the [Selected Repositories](../artifacts/delivery-evidence.md#selected-repositories) holding it, as [Initiative Branches](../artifacts/delivery-branches.md#initiative-branches) places it, each with its project checkout.

### 2. Prepare Each Initiative Branch

- For each selected repository, Apply [Publish Missing Branch](../artifacts/delivery-branches.md#publish-missing-branch "ƒ") in the project checkout with the initiative branch as [new branch](../artifacts/delivery-branches.md#new-branch), such as `i01/develop`, and its long-lived branch as [source branch](../artifacts/delivery-branches.md#source-branch), such as `develop`.
- Retain each provided [Branch Result](../artifacts/delivery-branches.md#branch-result); stop on a [Failure](../artifacts/delivery-branches.md#failure).

### 3. Retarget Open Epic Reviews

- Apply [Read Initiative Pull Requests](../artifacts/pull-request.md#read-initiative-pull-requests "ƒ") for the initiative the initiative record names, in the selected repositories, with the supplied [Issue Records](../artifacts/pull-request.md#issue-records).
- For each open epic review pull request among them whose head is an epic base of that long-lived branch and whose base is the long-lived branch:
  - Apply [Publish Pull Request](../artifacts/pull-request.md#publish-pull-request "ƒ") with its [Identity](../artifacts/pull-request.md#identity) and the initiative branch as its [base](../artifacts/pull-request.md#base-branch).
  - Retain the saved [Pull Request Record](../artifacts/pull-request.md#pull-request-record) it provides; stop on the [Failure](../artifacts/pull-request.md#failure) it provides when the record read back names another base.
- An epic review already merged into the long-lived branch is not retargeted.

### 4. Provide Adopted Branch

Provide [Branch Result](../artifacts/delivery-branches.md#branch-result) with the initiative branch in each selected repository and each retargeted pull request, or [Failure](../artifacts/delivery-branches.md#failure).
