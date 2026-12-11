# Delivery Branches

The long-lived branches, initiative branches, epic bases and task branches used for delivery.

## Operations

### Prepare Delivery Bases

The branches a task pull request targets.

#### 1. Read Long-Lived Branches

Run [Fetch Remote Branch](#fetch-remote-branch "ƒ") in the [project checkout](#project-checkout) with the [tooling branch](#tooling-branch), then Run [List Long-Lived Branches](#list-long-lived-branches "ƒ") with `--project` set to the checkout.

#### 2. List Existing Epic Bases

Run [List Epic Bases](#list-epic-bases "ƒ") in the project checkout for [Epic Identity](#epic-identity).

#### 3. Resolve Missing Branch Configuration

- If the listing reports the names unevaluable, or names no branch in [Changed Branches](#changed-branches):
  - Report the names as unevaluable, with their source.
  - Obtain the project's branch names before creating delivery branches.

#### 4. Require Confirmed Prerequisites

Require the caller's confirmed [prerequisite evidence](#prerequisite-evidence) before creating a base. The board status alone supplies no such evidence.

#### 5. Create Missing Epic Bases

- Read each merge target from the [initiative record](#initiative-record).
- For each base of a [Changed Branches](#changed-branches) long-lived branch that the [List Existing Epic Bases](#2-list-existing-epic-bases) listing lacks, with confirmed [Prerequisite Evidence](#prerequisite-evidence):
  - Apply [Publish Missing Branch](#publish-missing-branch "ƒ") in the project checkout with its [merge target](#merge-target) as [source branch](#source-branch), such as `main`, or `i07/main` for an initiative declaring that [initiative branch](#initiative-branches), and the [Epic-Base Name](#epic-base-name) as [new branch](#new-branch), such as `i07/e00/main`, meeting [Epic Bases](#epic-bases).
  - Retain the [Branch Result](#branch-result) or [Failure](#failure) it provides.

#### 6. Provide Prepare Delivery Bases

Provide [Epic-Base Names](#epic-base-names) after preparation, or [Failure](#failure) when preparation cannot complete.

### Publish Missing Branch

One epic base or [initiative branch](#initiative-branches) present on origin, published from its source branch where origin lacks it.

#### 1. Find Destination Branch

Run [Find Remote Branch](#find-remote-branch "ƒ") in the [project checkout](#project-checkout) with the [new branch](#new-branch); stop on failure.

#### 2. Publish Missing Destination

- Keep a destination the listing names as it stands.
- For a [Missing Destination](#missing-destination):
  - Run [Fetch Remote Branch](#fetch-remote-branch "ƒ") in the project checkout with the [source branch](#source-branch); stop on failure.
  - After a successful fetch, Run [Publish Delivery Branch](#publish-delivery-branch "ƒ") in the project checkout with that source and the new branch, and the supplied [Prerequisite Evidence](#prerequisite-evidence) for an epic base.

#### 3. Provide Published Branch

Provide [Branch Result](#branch-result) with the kept or published branch, or [Failure](#failure).

### Update Epic Base

The current merge target merged into an epic base.

#### 1. Resolve Epic Target

Take the [merge target](#merge-target) from the [initiative record](#initiative-record) and the epic base checkout’s path from [Epic-Base Name](#epic-base-name), meeting [Epic Bases](#epic-bases).

#### 2. Fetch Current Epic Base

Run [Fetch Remote Branch](#fetch-remote-branch "ƒ") in the [Project Checkout](#project-checkout) with that epic base; stop on failure.

#### 3. Prepare Epic Base Checkout

Run [Add Epic Base Worktree](#add-epic-base-worktree "ƒ") in the project checkout for an absent epic base checkout, and reuse an existing one; stop on failure, which a base checked out elsewhere returns.

#### 4. Fetch Merge Target

Run [Fetch Remote Branch](#fetch-remote-branch "ƒ") in the epic base checkout with the merge target, such as `main` or `i07/main`; stop on failure.

#### 5. Merge Current Target

Run [Merge Remote Branch](#merge-remote-branch "ƒ") in the epic base checkout with the target branch name, such as `main`, to merge `origin/main`. A conflict stops the update, leaves the pull request open and is reported.

#### 6. Publish Updated Epic Base

- After a successful merge:
  - Run [Push Epic Base](#push-epic-base "ƒ") in the epic base checkout.
  - Provide [Branch Result](#branch-result) with the updated branch, or [Failure](#failure).

### Update Task Branch

The current base merged into a unit's task branch.

#### 1. Fetch Current Task Base

Run [Fetch Remote Branch](#fetch-remote-branch "ƒ") in the [unit checkout](#unit-checkout) with [Base Branch](#base-branch), such as `i07/e00/main`.

#### 2. Stop on Fetch Failure

Stop on failure.

#### 3. Merge Current Task Base

Run [Merge Remote Branch](#merge-remote-branch "ƒ") in the unit checkout with the base name, such as `i07/e00/main`, to merge `origin/i07/e00/main`. A conflict stops the update, leaves the pull request open and is reported.

#### 4. Publish Updated Task Branch

- After a successful merge:
  - Run [Push Task Branch](#push-task-branch "ƒ") in the unit checkout with [Task Branch](#task-branch) as destination.
  - Provide [Branch Result](#branch-result) with the updated branch, or [Failure](#failure).

### Create Pull Request Worktree

The detached worktree where the graph reads the reviewed change.

#### 1. Fetch Verified Review Head

Run [Fetch Review Head](#fetch-review-head "ƒ") in the [project checkout](#project-checkout) of the repository the pull request changes, passing its number; stop on failure.

#### 2. Resolve Fetched Review Commit

Run [Read Checkout Revision](#read-checkout-revision "ƒ") on the project checkout for `FETCH_HEAD`.

#### 3. Check Verified Head

If the fetched commit differs from [Verified Head](#verified-head), provide a changed-head finding before creating a worktree.

#### 4. Place Review Worktree

Take the worktree path from the [pull request number](#pull-request-number), meeting [Review Worktrees](#review-worktrees).

#### 5. Check Existing Review Worktree

- If that worktree already exists:
  - Run [Read Checkout Revision](#read-checkout-revision "ƒ") in that review checkout for `HEAD`.
  - Run [Read Checkout Status](#read-checkout-status "ƒ") there.
  - Reuse it only at the verified head and when its status reports detached HEAD with no tracked or untracked changes.
  - Otherwise retain it and select an unused path suffixed with the verified commit.

#### 6. Add Detached Review Worktree

For an unused path, Run [Add Review Worktree](#add-review-worktree "ƒ") in the project checkout with that path and the verified commit.

#### 7. Confirm Review Checkout Head

Run [Read Checkout Revision](#read-checkout-revision "ƒ") in the selected review checkout for `HEAD` to confirm its commit.

#### 8. Provide Review Checkout

Provide [Worktree Result](#worktree-result) with the selected detached worktree path and head, or [Failure](#failure) with the discrepancy before measuring.

### Read Delivery Branches

The configured long-lived branches and existing epic bases.

#### 1. Fetch Tooling Branch

Run [Fetch Remote Branch](#fetch-remote-branch "ƒ") in the [project checkout](#project-checkout) with the [tooling branch](#tooling-branch); stop on failure.

#### 2. Read Declared Branch Names

Run [List Long-Lived Branches](#list-long-lived-branches "ƒ") with the supplied [checkout](#project-checkout), retaining unevaluable names with their source.

#### 3. List Current Epic Bases

Run [List Epic Bases](#list-epic-bases "ƒ") in the project checkout for [Epic Identity](#epic-identity).

#### 4. Provide Delivery Branches

Provide [Branch Names](#branch-names) and [Epic-Base Names](#epic-base-names), or [Failure](#failure) with any missing configuration.

## Commands

### List Epic Bases

Print one epic's base branch names with one name per line and provide [Epic-Base Names](#epic-base-names "●") to the requester, or [Failure](#failure "●") if the operation fails.

<big><pre>
git ls-remote --heads origin 'refs/heads/[**&lt;epic-branch-prefix&gt;**](#epic-identity "○")/*' | cut -f2 | sed 's|refs/heads/||'
</pre></big>

- Run in the [Project Checkout](#project-checkout "○").

- A base is `<epic-branch-prefix>/<name>` whose `<name>` is a [long-lived branch](#branches), named as [Epic Bases](#epic-bases) states.
- The prefix has the form `i<initiative-number>/e<epic-number>`. **Example:** `i07/e00`; a corresponding base is `i07/e00/main`.

### Find Remote Branch

Print one branch's name when origin holds it, and nothing when it does not, and provide [Remote Branch](#remote-branch "●") to the requester, or [Failure](#failure "●") if the operation fails.

<big><pre>
git ls-remote --heads origin 'refs/heads/[**&lt;branch&gt;**](#remote-branch "○")' | cut -f2 | sed 's|refs/heads/||'
</pre></big>

- Run in the [Project Checkout](#project-checkout "○").

### List Long-Lived Branches

Print the long-lived branch names with one name per line and provide [Branch Names](#branch-names "●") to the requester, or [Failure](#failure "●") if the operation fails.

<big><pre>
cd "[**&lt;workspace&gt;**](#workspace "○")" && &#92;
  "[**&lt;workspace&gt;**](#workspace "○")/scripts/sbx" python3 skills/work-planner/scripts/sync.py &#92;
  --names &#92;
  --project '[**&lt;checkout&gt;**](#project-checkout "○")'
</pre></big>

- The names are the ones [Branches](#branches) declares. Standard error carries their source: the configuration path, the commit and the repository.
- An absent, empty or unreadable statement, or a tooling branch resolving to no commit, prints `unevaluable:` with the source and why, and exits 1.

### Fetch Remote Branch

Fetch one source branch from origin and provide [Branch Result](#branch-result "●") to the requester, or [Failure](#failure "●") if the operation fails.

Run in the [Checkout](#checkout "○").

<big><pre>
git fetch origin '[**&lt;source-branch&gt;**](#source-branch "○")'
</pre></big>

### Publish Delivery Branch

Create a remote epic base or initiative branch from the fetched source branch and provide [Branch Result](#branch-result "●") to the requester, or [Failure](#failure "●") if the operation fails.

<big><pre>
git push origin 'origin/[**&lt;source-branch&gt;**](#source-branch "○"):refs/heads/[**&lt;new-branch&gt;**](#new-branch "○")'
</pre></big>

- Run in the [Project Checkout](#project-checkout "○").
- Require [Missing Destination](#missing-destination "○") before executing the command, and [Prerequisite Evidence](#prerequisite-evidence "○") for an epic base.

### Merge Remote Branch

Merge one fetched remote branch into the branch of the checkout it runs in and provide [Branch Result](#branch-result "●") to the requester, or [Failure](#failure "●") if the operation fails.

Run in the [Checkout](#checkout "○").

<big><pre>
git merge --no-edit 'origin/[**&lt;source-branch&gt;**](#source-branch "○")'
</pre></big>

- Every worktree of a repository shares one stash list, so a delivery session that stashes names its entry with a message no other session's entry carries, and acts on that entry alone.

- **Found.**
  An entry is found by its message, never by its position in the list.
- **Restored.**
  An entry is restored with `git stash apply` on that entry's commit, never with a bare `git stash pop`, which takes whichever entry tops the list.
- **Dropped.**
  The session that made an entry drops it once restored, by the `stash@{<n>}` reference its message holds at that moment, since `git stash drop` takes no bare commit.
- eg `git stash push -m "i11/e10/w29 before base merge"`, then `git stash list --format='%H %gd %s'` to find the entry, `git stash apply <entry-commit>`, and `git stash drop "stash@{<n>}"`.

### Push Epic Base

Push the epic base checked out where it runs to its configured upstream and provide [Branch Result](#branch-result "●") to the requester, or [Failure](#failure "●") if the operation fails.

<big><pre>
git push
</pre></big>

- Run in the [Checkout](#checkout "○").
- Require [Successful Merge](#successful-merge "○") before executing the command.

### Push Task Branch

Push the head of the checkout it runs in to its named remote task branch and provide [Branch Result](#branch-result "●") to the requester, or [Failure](#failure "●") if the operation fails.

<big><pre>
git push origin 'HEAD:refs/heads/[**&lt;task-branch&gt;**](#task-branch "○")'
</pre></big>

- Run in the [Unit Checkout](#unit-checkout "○").
- Require [Successful Merge](#successful-merge "○") before executing the command.

### Check Task Worktree

Validate one retained task checkout without changing its files or branch and provide [Verified Task Worktree](#verified-task-worktree "●"), or [Failure](#failure "●") if validation fails.

<big><pre>
cd "[**&lt;workspace&gt;**](#workspace "○")" && &#92;
  "[**&lt;workspace&gt;**](#workspace "○")/scripts/sbx" python3 skills/work-planner/scripts/delivery-branches.py &#92;
  --project '[**&lt;project-checkout&gt;**](#project-checkout "○")' &#92;
  --worktree '[**&lt;unit-worktree&gt;**](#worktree-path "○")' &#92;
  --branch '[**&lt;task-branch&gt;**](#task-branch "○")' &#92;
  --head '[**&lt;preparation-head&gt;**](#preparation-head "○")'
</pre></big>

- The checkout must meet [Prepared Task Worktrees](#prepared-task-worktrees). A mismatch retains its files and branch and blocks reuse.
- A relative worktree path resolves against the project checkout that created it.

### Add Task Worktree

Create a task branch and worktree at the fetched base and provide [Worktree Result](#worktree-result "●") to the requester, or [Failure](#failure "●") if the operation fails.

<big><pre>
git worktree add '[**&lt;worktree-path&gt;**](#worktree-path "○")' -b '[**&lt;task-branch&gt;**](#task-branch "○")' 'origin/[**&lt;base&gt;**](#base-branch "○")'
</pre></big>

- Run in the [Project Checkout](#project-checkout "○").
- Require [Prerequisite Evidence](#prerequisite-evidence "○") before executing the command.

- The path resolves against the directory the command runs in, so supply it as [Task Branches](#task-branches) anchors it rather than relative to a linked worktree.

### Fetch Review Head

Fetch one pull request head into FETCH_HEAD and provide [Checkout Commit](#checkout-commit "●") to the requester, or [Failure](#failure "●") if the operation fails.

Run in the [Project Checkout](#project-checkout "○").

<big><pre>
git fetch origin pull/[**&lt;pull-request-number&gt;**](#pull-request-number "○")/head
</pre></big>

### Add Epic Base Worktree

Create the worktree for an existing epic base and provide [Worktree Result](#worktree-result "●") to the requester, or [Failure](#failure "●") if the operation fails.

<big><pre>
git worktree add '[**&lt;worktree-path&gt;**](#worktree-path "○")' '[**&lt;epic-base&gt;**](#epic-base-name "○")'
</pre></big>

- Run in the [Project Checkout](#project-checkout "○").

- The path resolves against the directory the command runs in, so supply it as [Epic Bases](#epic-bases) anchors it rather than relative to a linked worktree.

### Add Review Worktree

Create a detached worktree at the fetched review head and provide [Worktree Result](#worktree-result "●") to the requester, or [Failure](#failure "●") if the operation fails.

<big><pre>
git worktree add --detach '[**&lt;worktree-path&gt;**](#worktree-path "○")' [**&lt;head-commit&gt;**](#verified-head "○")
</pre></big>

- Run in the [Project Checkout](#project-checkout "○").

- The path resolves against the directory the command runs in, so supply it as [Review Worktrees](#review-worktrees) anchors it rather than relative to a linked worktree.

### Fetch Branch Protection

Save the target branch protection response and provide [Target Requirements](#target-requirements "●") to the requester, or [Failure](#failure "●") if the operation fails.

<big><pre>
gh api 'repos/[**&lt;owner&gt;**](#repository "○")/[**&lt;repo&gt;**](#repository "○")/branches/[**&lt;target-branch&gt;**](#target-branch "○")/protection' &gt; '[**&lt;branch-protection-file&gt;**](#output-files "○")'
</pre></big>

### Fetch Active Branch Rules

Save every active rule for the target branch and provide [Target Requirements](#target-requirements "●") to the requester, or [Failure](#failure "●") if the operation fails.

<big><pre>
gh api --paginate 'repos/[**&lt;owner&gt;**](#repository "○")/[**&lt;repo&gt;**](#repository "○")/rules/branches/[**&lt;target-branch&gt;**](#target-branch "○")' &gt; '[**&lt;branch-rules-file&gt;**](#output-files "○")'
</pre></big>

### Read Checkout Revision

Resolve one revision to its commit in the selected checkout and provide [Checkout Commit](#checkout-commit "●") to the requester, or [Failure](#failure "●") if the operation fails.

<big><pre>
git -C '[**&lt;checkout&gt;**](#checkout "○")' rev-parse '[**&lt;revision&gt;**](#revision "○")^{commit}'
</pre></big>

### Read Checkout Status

Report branch or detached-HEAD state and tracked and untracked changes in one checkout and provide [Checkout Status](#checkout-status "●") to the requester, or [Failure](#failure "●") if the operation fails.

<big><pre>
git -C '[**&lt;checkout&gt;**](#checkout "○")' status --porcelain --branch
</pre></big>

## Fields

### Tooling Branch

The branch whose `config/` folder holds every declaration a project makes to this skill: `workspace`. Every run reading a declaration reads it at one revision, the tooling branch's remote head `origin/workspace`, in the repository its checkout locates, whatever branch it evaluates. Which worktree the checkout is, what its working files hold and what any other branch carries choose nothing.

- Fetch `workspace` before the read, so its remote head is current.
- `tooling.py` reads each declaration at that revision.
- eg [Branches](#branches) and [Required Criteria](epic-issue-body.md#required-criteria).

### Branches

The project's long-lived branch names, declared in `config/branches` on its [tooling branch](#tooling-branch), one name per line.

- Epic bases, initiative branches, review pull requests, task targets and hot-fix targets are evaluated against those names. An epic base, an initiative branch, and the long-lived branch either is cut from, need not carry the statement.

- eg `docker`, `main`, `workflows` and `workspace` in workflow-server's `config/branches`.

### Planning-Records Branch

The [planning-records branch](../configuration.md#planning-records) takes direct pushes and is never reviewed.

- A change to it, a planning record or a file a work item declares on it, is committed in the engineering worktree and pushed.
- It has no epic base, task pull request or review pull request, so an epic's review pull requests cover its other long-lived branches alone.
- A unit changing that branch alone opens no pull request: its rows link the pushed commit, which delivers them.
- The task session pushes these files itself, and the remote's notice that the push bypassed a branch rule is its expected result.

### Epic Bases

The epic's base-branch collection, one branch per changed long-lived branch.

- Each long-lived branch an epic changes, other than the [planning-records branch](#planning-records-branch), which takes direct pushes, has a base branch, named for the initiative, the epic and that branch, and rooted in its [merge target](#merge-target). Its prerequisite epics are [delivered](epic.md#delivered-epic).
- eg `i07/e00/main` for an epic base cut from `main`, or from `i07/main` where the initiative declares that branch.
- The base's last segment is its long-lived branch, whose merge target it merges and is merged into.
- Each base is worked in one worktree, named by the base under the worktree directory of the repository's main working tree.
- eg `i07/e00/main` merges `main` and is checked out at `.worktrees/i07/e00/main`.
- Every pull request delivering the epic's tasks targets that epic base.
- Each base merges into its merge target through its epic review pull request. When the epic counts as delivered is [Delivered Epic](epic.md#delivered-epic). Another epic still incomplete holds no base back unless it is a prerequisite.

### Initiative Branches

An initiative's optional integration branch for one long-lived branch, through which its whole work reaches that branch in one merge. Its declaration, name and validity are [Initiative Branch](initiative-issue-body.md#initiative-branch).

- It lives in each repository where the initiative's epics change that long-lived branch. Each such repository holds its own, cut from that long-lived branch, and its own [initiative review](pull-request.md#initiative-review) into it.
- An initiative declaring none has no initiative branch, and its epic bases merge into their long-lived branches.
- Each of its epic bases for that long-lived branch is cut from it, and its epic review pull request targets it.
- Each repository's initiative review merges it into its long-lived branch; when that review opens is the [Unmerged](initiative.md#delivery-findings) finding, and when the initiative completes is [Delivery State](initiative.md#delivery-state).
- It has no worktree of its own: epic review pull requests and the initiative review pull request change it.
- `initiative_branch.repositories` gives the repositories an initiative changes.

### Merge Target

The branch an epic base is cut from and merges into: the [initiative branch](#initiative-branches) the [initiative record](#initiative-record)'s `Branch:` lines name for the base's long-lived branch, its last segment, or that long-lived branch while they name none. The base's name alone does not give it. `initiative_branch.merge_target` implements it. eg `main`, or `i07/main`

- A base has merged once it has merged into its merge target, through its epic review pull request, or into its long-lived branch, whatever its merge target.

### Review Worktrees

The detached checkout path for a reviewed pull request, named by its repository-local number under the `pr` folder of the worktree directory of the repository's main working tree.

- eg `.worktrees/pr/950` for pull request 950.

### Task Branches

A collection of task-branch, base-branch and worktree-path triples for the unit. Each task branch is cut from the epic base for the long-lived branch the unit changes, named for its initiative, epic and first task in lowercase separated by slashes, and hyphenated with a slug of at most four words from its Description when one exists: `i01/e02/w04-write-defaults`. The unit's pull request is opened from this branch into that base.

- **Changed branches.**
  A unit changes every long-lived branch named by a file its rows' work items list in their [Component](work-item.md#component) declarations; a file on the [planning-records branch](#planning-records-branch) is pushed to it, with no task branch. A unit of an epic with one base changes that base.
- **Unplanned rows.**
  A free row linking no work item is unplanned: its session writes the work item after dispatch. Its unit changes every epic base, and the session opens a pull request only from each branch its work changes.
- **Several long-lived branches.**
  A unit whose rows name more than one long-lived branch takes one task branch per epic base it changes, cut from that base, since the bases share no history. Each is the unit's branch with the base's long-lived branch as its last slug word, and opens its own pull request into its own base.
- eg `i01/e02/w04-write-defaults-main` from `i01/e02/main` and `i01/e02/w04-write-defaults-workflows` from `i01/e02/workflows` for a unit changing `main` and `workflows`.
- **Hot-fix.**
  A hot-fix works on the branch its [Branch](hotfix.md#branch) names.

Each worktree is named by its branch under the worktree directory of the repository's main working tree.

### Prepared Task Worktrees

A retained task worktree is registered to the project repository, on its recorded task branch and full preparation head, with no tracked or untracked changes.

### Preparation Head

The full commit recorded immediately after the task checkout is created.

### Verified Task Worktree

The validated repository registration, worktree path, task branch and preparation head, with clean tracked and untracked state.

### Epic Identity

The initiative and epic identifier, with an epic branch prefix of `i<initiative-number>/e<epic-number>`. eg `i07/e00`

### Changed Branches

The long-lived branches the unit changes.

### Prerequisite Evidence

The caller’s confirmed evidence that the prerequisite epics are [delivered](epic.md#delivered-epic), each of their bases having [merged](#merge-target), and, for a merge target that is an [initiative branch](#initiative-branches), the [Branch Result](#branch-result) naming that branch published in the repository.

### Source Branch

The source branch name without the `origin/` prefix.

### Initiative Record

The supplied current issue JSON of the epic's initiative, as [Initiative Record](initiative.md#initiative-record) defines it.

### Epic-Base Name

The full epic-base branch name. eg `i07/e00/main`

### New Branch

The full name of the epic base or initiative branch a publication creates. eg `i07/e00/main`, `i07/main`

### Task Branch

The destination task branch name. eg `i07/e00/w01-queue-plan`

### Base Branch

The fetched base from which the task branch is rooted. eg `i07/e00/main`

### Worktree Path

The caller-composed lasting path, resolved against the checkout running the command and placed under the project’s worktree directory. eg `.worktrees/i07/e00/w01-queue-plan`

### Pull Request Number

The repository-local pull request number. eg `950`

### Verified Head

The literal verified head commit used to read a reviewed change.

### Target Branch

The long-lived or initiative target branch whose current protection and active rules govern readiness. eg `main`

### Output Files

Destination paths for the requested protection and active-rule responses. eg `branch-protection-file: protection.json`, `branch-rules-file: branch-rules.json`

### Branch Names

The configured long-lived names, with the configuration path, commit and repository identifying their source on standard error.

### Epic-Base Names

The full existing epic-base names, one per line.

### Branch Result

The created, fetched, merged or published branch and successful command result.

### Worktree Result

The selected checkout path, branch or detached head, and base where applicable.

### Target Requirements

The complete branch-protection and active-rule responses.

### Checkout Commit

The commit a selected checkout’s revision resolves to.

### Checkout Status

Branch or detached-HEAD state and all tracked and untracked changes.

### Workspace

The checkout holding the installed skill, its scripts and tests.

### Repository

The owner and repository addressed by the operation, written as `owner/repo`.

### Project Checkout

The project repository checkout supplied for branch and delivery reads or writes.

### Unit Checkout

The task branch checkout supplied for this unit.

### Checkout

The supplied repository checkout in which a git operation acts; callers name the project, epic base, unit or review checkout for that call.

### Revision

The fetched commit or revision evaluated by the run. eg `origin/i07/e00/main`

### Failure

The operation and error, discrepancy or missing evidence that prevents a verified result.

### Missing Destination

A destination branch origin lacks: a listing of origin's heads, run in the [project checkout](#project-checkout), names no branch of its name. A failed listing evidences nothing, and a destination the listing names exists.

### Remote Branch

The full name of one branch looked up on origin, and the listing's output: that name when origin holds it, empty when it does not. eg `i07/main`

### Successful Merge

The successful result of merging the fetched source into the checked-out branch.

## Guidance

### Initiative Branch Choice

The recommended branch decision for an initiative's body. A long-lived branch whose epics' work must reach it together, in one merge, takes an [initiative branch](#initiative-branches); one where each epic's work stands on its own as it merges takes none.

### Producer Outputs

A task row naming another epic's row starts once that row is delivered and each output it delivered is available on its declared branch. `board.Outputs` and `board.Board.integrated` implement it.

- **The output.**
  Each merged pull request the producer row links carries its merge commit, on the long-lived branch its base names. Each commit the row links is an output on the [planning-records branch](../configuration.md#planning-records), which takes direct pushes and has no epic base.
- **Available.**
  A linked commit is an ancestor of the remote planning-records branch. A product output is an ancestor of the consumer epic's base on its branch, as the remote holds it at the evaluated commit, or, while the consumer has no base there, of the initiative branch its [initiative record](#initiative-record) declares for that long-lived branch, else of the long-lived branch itself. A pull-request output another repository holds is available once it has reached its long-lived branch or, for a consumer of the producer's initiative, the [initiative branch](#initiative-branches) that initiative declares for it: delivered there, or carried there by an integration pull request merged after it. An output carried into a declared initiative branch reaches the long-lived branch once that repository's initiative review merges after it.
- **Not available.**
  A merge into the producer's own base alone, a merge into a ref that is neither an epic base, an [initiative branch](#initiative-branches) nor a long-lived branch, such as a task branch, an output recording no merge commit, a commit the checkout does not hold, a planning commit absent from the remote planning-records branch, and a consumer product base moved to a commit without the output each leave the row waiting.
- **Not gates.**
  The producer epic's other rows and its closure.
- **Record.**
  Each reading names the producer row, the delivery, the output commit, the consumer revision and commit, and the answer. The integration, review and human-approval gates on each epic stand apart from it.
- eg `#944 W02: E00:W01 #9 3f2a1c0d9b1e available at origin/i07/e01/main 8c4d2e7a1f30`.
