# Jira Screens

The exact pages and buttons, as they were in December 2026 on `rheanne-mcintosh.atlassian.net`. Jira changes its screens often. If something isn't where this says, look for it nearby, then tell the user what changed so this file can be updated.

`<site>` is the site's address and `<KEY>` is the new space's key.

## Create the space

1. In the sidebar, go to **Spaces**, then select **Create space**.
2. Select **Kanban**, then **Use template**.
3. Fill in **Name**. Set **How your space is managed** to **Company-managed**. Check the **Key**, which Jira fills in from the name.
4. Select **Next**.
5. On **Let's set up your space**, leave everything as it is and select **Next**. This is when the space is created.
6. On **Your space is ready**, select **I'll do this later**.
7. On **Connect your work**, select **Done**.

## Switch the schemes

In **Space settings**:

| Setting | Page | Steps |
|---|---|---|
| Work types | **Work items → Types** | **Actions → Use a different scheme**, keep **Choose an existing issue type scheme**, choose the scheme, **OK** |
| Workflow | **Workflows** | **Switch Scheme**, choose the scheme, **Associate**, **Associate** again, wait for the progress bar, **Acknowledge** |
| Screens | **Work items → Screens**, or `<site>/plugins/servlet/project-config/<KEY>/screens` | **Actions → Use a different scheme**, choose the scheme, **Associate** |
| Fields | **Work items → Fields**, or `<site>/jira/software/c/projects/<KEY>/settings/fields` | **Actions → Use a different scheme**, choose the scheme, **Save** |

The **Summary** page, which lists the schemes in use, is `<site>/plugins/servlet/project-config/<KEY>/summary`. A scheme that still starts with the new key didn't switch.

## Set up the board

Open the board, select **⋯** next to its name, then **Board settings**.

**Sub-filter:** in **Details**, replace the **Sub-filter query**, then select the tick.

**Board filter:** in **Details**, under **Board filter**. **Filter query** shows what it is now. If it differs from the one in Step 4 only by quotes around the key, leave it. Otherwise:

1. Select **Edit filter query**, which opens the filter's own page.
2. Select **JQL**, replace the whole query, then select the search icon. Any epics should now be in the results.
3. Select **Save filter**, then **Save changes**. Don't choose **Save as a copy**, because the board would keep using the old one.
4. Reload **Details** and check **Filter query** has changed.

**Columns:** on the **Kanban board** tab, select the **⋯** at the right-hand end of the toolbar, then **Configure columns**. This isn't the **⋯** next to the board's name, which leads to **Board settings**.

It opens a window. Nothing is saved until you select **Publish**, and closing it or selecting **Cancel** loses the changes. **Backlog**, described as "A dedicated space away from the board", is always there and is separate from the board's own columns. **Hidden statuses** holds the statuses that don't show on the board.

A new board has its own Backlog column, then Selected for development, In Progress and Done. Each column and status has a **⋯** menu, which appears when you hover over it.

*Unchecked: these steps come from looking at the window on a board that was already set up. They haven't been tried on a new space. Correct them here the first time they are.*

1. Move the **Idea** status into the **Backlog** described above, with **Move status left** in its **⋯** menu.
2. Remove the board's own **Backlog** column with **Remove column** in its **⋯** menu.
3. Select the name of the **Selected for development** column and change it to `To Do`.
4. Select **+** after the last column to add `Testing`, then again to add `Cancelled`.
5. Move the **To Do**, **Testing** and **Cancelled** statuses into the columns with the same names.
6. Hide the **Selected for development** status with **Hide status** in its **⋯** menu.
7. Move the **Testing** column before **Done** with **Move column left** in its **⋯** menu.
8. Check the columns and statuses against Step 4, then select **Publish**.

Only move or hide statuses here. Never rename, delete or create one, even though the window says you can: the statuses belong to the workflow every space shares. If a step seems to need it, select **Cancel** and ask the user.

**Tabs:** on the board itself.

1. Hover over **Calendar**, **Forms**, **Development** and **Docs** in turn, select **⋯**, then **Remove**.
2. Select **+**, choose **Backlog**, then **Add to navigation**.
3. Drag the tabs into order.

**Name, swimlanes and time zone:** in **Board settings**. `<board>` is `<site>/jira/software/c/projects/<KEY>/boards/<board number>`.

| Setting | Page | Steps |
|---|---|---|
| Name | **Details**, or `<board>/settings/filter` | Replace **Board name**, then select the tick |
| Swimlanes | **Swimlanes**, or `<board>/settings/swimlanes` | Set **Select method** to **None**. It saves as you choose |
| Time zone | **Working Days**, or `<board>/settings/time` | Set **Region** to **System default**, and check **Timezone** says London. It saves as you choose |

**Scrolling:** on the board itself.

1. Clear any search or filter on the board, because saving in step 3 saves those too.
2. Select the **View settings** icon, then set **Scrolling** to **Whole board**.
3. If a **Save or reset view settings** icon appears, select it, then **Save board**, then **Save** on the confirmation. Without this, the change isn't saved for the space.

### When a click doesn't work

- **Dragging a status or column does nothing:** use the move options in its **⋯** menu instead, which move it one column at a time.
- **Not all the columns are visible:** scroll the **Configure columns** window sideways, or make the browser window wider.
- **The sub-filter doesn't take what you type:** the first click only opens the editor. Click inside it again, select everything, then type.
- **Renaming adds to the old name instead of replacing it:** triple-click the name so it is all selected, then type.
- **A tab's ⋯ can't be clicked:** it only appears while the pointer is over the tab. Hover first, then click straight away.

## Turn off Standups

In **Space settings → Features**, or `<site>/jira/software/c/projects/<KEY>/settings/features`, switch **Standups in Jira** off. It saves straight away.

**Stand-up** stays in the board's toolbar **⋯** menu even when this is off, so check the switch and not the menu.

## Clear up

What Jira creates, and where to find it. Delete in this order, because Jira won't delete anything still in use:

| Order | Item | Name | Page |
|---|---|---|---|
| 1 | Workflow scheme | `<KEY>: Software Simplified Workflow Scheme` | `<site>/secure/admin/ViewWorkflowSchemes.jspa`, under **Inactive** |
| 2 | Workflow | `Software Simplified Workflow for Project <KEY>` | `<site>/jira/settings/issues/workflows`, **Inactive workflows** tab |
| 3 | Work type scheme | `<KEY>: Kanban Issue Type Scheme` | `<site>/jira/settings/issues/issue-type-schemes` |
| 4 | Work type screen scheme | `<KEY>: Kanban Issue Type Screen Scheme` | `<site>/jira/settings/issues/issue-type-screen-schemes` |
| 5 | Three screen schemes | `<KEY>: Kanban Bug Screen Scheme`, `<KEY>: Kanban Default Screen Scheme`, `<KEY>: Kanban Epic Screen Scheme` | `<site>/jira/settings/issues/screen-schemes` |
| 6 | Three screens | `<KEY>: Kanban Bug Screen`, `<KEY>: Kanban Default Issue Screen`, `<KEY>: Kanban Epic Screen` | `<site>/jira/settings/issues/screens` |

Pages 4 to 6 can be filtered by adding `?orderBy=name&pageNumber=1&searchFilter=<KEY>`. The filter matches the letters anywhere in a name, so still read each one. Without the filter, the list runs over several pages.

Each item has **Delete** in its **⋯** menu, or as a link beside it for workflow schemes, followed by a confirmation page that names it. Some names may end in `(1)`, as the _Skills Stash_ ones do.

## Connect GitHub

Once the repository exists, connect it with the `create-github-repository` skill, which has the steps in its `references/github.md`.
