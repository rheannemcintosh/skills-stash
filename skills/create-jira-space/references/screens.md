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

**Columns:** in **Columns and statuses**, under **Map statuses to columns**. A new board has Backlog, Selected for development, In Progress and Done. Changes save as you make them.

1. Move the **Idea** status into **Kanban backlog**.
2. Delete the **Backlog** column with its bin icon.
3. Rename the **Selected for development** column to `To Do`.
4. Select **+** to add `Testing`, then again to add `Cancelled`.
5. Move the **To Do**, **Testing** and **Cancelled** statuses into the columns with the same names.
6. Move the **Selected for development** status into **Unmapped statuses**. It then disappears.
7. Move the **Testing** column before **Done**.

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

- **Dragging a status does nothing:** select its card, press Space to pick it up, use the left and right arrow keys to move it one column at a time, then press Space to drop it. Columns move the same way, from the handle beside their name.
- **Not all the columns are visible:** make the browser window wider.
- **The sub-filter doesn't take what you type:** the first click only opens the editor. Click inside it again, select everything, then type.
- **Renaming adds to the old name instead of replacing it:** triple-click the name so it is all selected, then type.
- **A tab's ⋯ can't be clicked:** it only appears while the pointer is over the tab. Hover first, then click straight away.

## Turn off Standups

In **Space settings → Features**, or `<site>/jira/software/c/projects/<KEY>/settings/features`, switch **Standups in Jira** off. It saves straight away.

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
