

========== SV-6200 [Task] Board Backlog updated 2026-11-26T12:27:12.810-0500 parent None
FR – Display Total Upcoming Scheduled/Booked Labor Hours
--- description ---
**Client Name:** Premier Trailer Repair Inc.  
**Requested By:** Brian Welch  
**Number of Users:** 3

‌

---

‌

### **Detailed Description of Feature Requested:**

Add a way to view the **total number of estimated labor hours across all open/upcoming Work Orders**.

Currently:

* Total hours are visible per individual Work Order.
* Reporting typically reflects completed or historical labor.
* There is no consolidated view showing total upcoming booked hours.

Requested enhancement:

* Display a summary showing:

    * Total estimated hours for all open Work Orders.
    * Optionally filter by:
    
        * Date range
        * Technician
        * Location
        * Status (Estimate, In Progress, Scheduled, etc.)
        
    
* This could be shown:

    * On the Work Orders dashboard
    * On the Schedule page
    * Or as a dedicated report
    

‌

---

‌

### **Why It Matters / Impact:**

Shops need visibility into:

* Upcoming workload.
* Capacity planning.
* Technician scheduling.
* Revenue forecasting.

Without this visibility:

* It’s difficult to know how many hours are already committed.
* Harder to plan staffing.
* Harder to determine availability for new jobs.

‌

---

‌

### **Use Case / Example Scenario:**

Brian wants to know:

* “How many labor hours are currently booked for the next two weeks?”

Instead of manually adding up each Work Order, the system would show:

Total Upcoming Booked Hours: 126.5 hrs

This helps him:

* Plan technician availability.
* Decide whether to take on more work.
* Forecast revenue.


--- comments ---
[2026-04-24 Ryan Fyfe] <custom data-type="mention" data-id="id-0">@Sasha Grosman</custom> This Medium ticket hasn't had activity in -890 hours. Please update the status or add a comment if this is blocked.
[2026-11-14 Matthew Barge] Partly delivered. I checked this request against the released code (main, Nov 13, 2026), part by part, and a second check confirmed it.

Already live (delivered by SV-8657, SV-8698):

* A report that totals estimated hours across open work orders
* Filter by status
* Filter by location

Still open:

* One clear 'Total upcoming booked hours' figure: The WIP figure is a signed Labor Delta (estimate minus clocked), so jobs running over estimate subtract from the total, it is split per tab, and it counts only approved lines; there is no plain sum of estimated hours for all open work orders on the Work Orders list, board, dashboard or Schedule
* Filter by date range (e.g. next two weeks): WIP has only a single 'As of' snapshot date (WorkInProgressReport.vue:822); no upcoming date window anywhere
* Filter by technician: WIP filters are As of, Advisor, Customer, Asset, Location (WorkInProgressReport.vue:820-898); no technician filter. The Schedule capacity hover lists per-tech hours for one day, and only for hours already placed as shifts
* Shown on the Work Orders dashboard or the Schedule page: Board cards show estimated hours per work order only (work-orders/displays/board/boardFields.ts:56); Schedule bars count only scheduled shift hours (capacity.ts:336), not unscheduled estimates

Leaving this ticket open for the parts that aren't built yet. (Nov 14, 2026 backlog review.)
--- attachments ---


========== SV-9356 [Story Defect] Open updated 2026-11-26T12:27:15.760-0500 parent SV-9232
Schedule — Dropping a work order with no remaining hours does nothing, no message shown
--- description ---
**Description**  
When a work order has no remaining hours to schedule, dropping it on the board silently does nothing — no dialog opens, no shift is created, and no message explains why. The drop target highlights and accepts the release, so the user believes the action worked. Spec requires the user be told there is nothing left to schedule.

**Steps to Reproduce**

1. Schedule → Day view → Wed, Aug 19, 2026
2. Locate **S3-13772 Weview Landscaping** in the left panel — card reads "11 lines" with no hours figure
3. Drag it onto the **QA ServiceManager** row at \~10:00 AM
4. Release
5. Repeat onto the department header row

**Expected Result**  
A message stating there is nothing left to schedule on this work order. Drop is rejected explicitly.

**Actual Result**  
Drop target highlights and accepts the release. Nothing is created, no dialog appears, no toast or error is shown. The board is unchanged and the user gets no feedback either way.  

![](blob:https://media.staging.atl-paas.net/?type=file&localId=1d31439bb4da&id=e23e32df-6459-49a9-854a-bae449db0a08&&collection=&height=null&occurrenceKey=null&width=null&__contextId=null&__displayType=null&__external=false&__fileMimeType=null&__fileName=null&__fileSize=null&__mediaTraceId=null&url=null)

--- comments ---
[2026-08-20 Milos Vasic] <custom data-type="mention" data-id="id-0">@Branko Cicovic</custom> please lets work on design for this as do it as fast follow.  

--- attachments ---
screen-capture (7).webm

========== SV-9518 [Story] Open updated 2026-11-26T12:27:14.660-0500 parent None
Carry Over Technician Shifts and Work Orders Across Multiple Days
--- description ---
## Reported By

**Customer:** Paula Shonaman

**Company:** L&L Mechanical

**Email:** [shonamanp@gmail.com](mailto:shonamanp@gmail.com)

**Number of Users:** 27

**Source:** [Intercom](https://app.intercom.com/a/apps/u6fon4u9/inbox/inbox/conversation/215475641916917)

## Summary

Add an option within the **Schedule** that allows users to carry a technician’s scheduled **Work Order/shift** over to the following day or for a **user-defined number of days**.

### Requested Behavior

When scheduling a Work Order for a technician, provide a **Carry Over** option that allows the user to choose how long the scheduled work should continue, for example:

* Carry over to the **next day**
* Carry over for a **selected number of days**
* **Continue until completed**

The carried-over schedule should respect the technician’s available working hours for each day.

### Why It Matters

Many shop jobs require technicians to work on the same Work Order across multiple days. Currently, users may need to manually schedule the job again for each additional day. Allowing users to specify how many days the work should carry over would make multi-day scheduling faster and provide a more accurate view of technician availability and ongoing jobs.

## Customer's Own Words

\> Good morning, very early morning for you. At any time is there going to be an update on the schedule which you can carry over appointment to the next day?

---

\*Posted by ShopView PowerTools\*

\*PowerTools submitter: Mike Freeman (mike.freeman@shopview.com)\*
--- comments ---

--- attachments ---
intercom-conversation-215475641916917.txt

========== SV-9519 [Bug] Done updated 2026-09-25T09:52:24.916-0500 parent None
Work Order Created From Schedule Is Not Automatically Assigned to Selected Technician’s Schedule
--- description ---
## Reported By

**Customer:** Roman Trickey

**Company:** Midwest Fleet and Equipment Service

**Email:** [roman.trickey@mdprllc.com](mailto:roman.trickey@mdprllc.com)

**Number of Users:** 11

**Source:** [Intercom](https://app.intercom.com/a/apps/u6fon4u9/inbox/inbox/conversation/215475652652538)

## **Summary**

When creating a new Work Order directly from the **Schedule** in a technician’s time slot, the Work Order is successfully created, but it does not appear on the technician’s Schedule. The user has to return to the Schedule, find the newly created Work Order, and manually assign/schedule it again.

The customer reported that this behavior started after the recent update and has resulted in missed customer service calls.

## **Steps to Reproduce**

1\. Go to the **Schedule** page.

2\. Select a time slot under a specific technician.

3\. Create a **new Work Order** from that scheduled time slot.

4\. Complete and save the new Work Order.

5\. Return to the Schedule.

6\. Notice that the Work Order was successfully created but is **not scheduled/assigned to the technician** where it was originally created.

7\. Search for the newly created Work Order.

8\. Manually add/assign it to the technician’s Schedule.

## **Expected Result**

When a new Work Order is created directly from a technician’s time slot on the Schedule, it should automatically appear on that technician’s Schedule at the selected date and time.

## **Actual Result**

The Work Order itself is created successfully, but the scheduled assignment is not created. The user must return to the Schedule and manually assign the Work Order again.

## Customer's Own Words

\> when i make a work order on the schedule they dont appear i have to go back and add it as a existing work order

\> ive missed a couple of customers service calls because of it

\> it started happening since the update

---

\*Posted by ShopView PowerTools\*

\*PowerTools submitter: Mike Freeman (mike.freeman@shopview.com)\*
--- comments ---
[2026-08-27 Dipesh Changawala] <custom data-type="mention" data-id="id-0">@Bilal Muzamil</custom> QA env has been created.
[2026-08-27 Bilal Muzamil] **OVERALL QA STATUS: PASSED**

Tested on the QA branch **sv9519.qa.shopview.com** (build v26.35.5-92c05c7). All 4 checks passed — a Work Order created from a technician's Schedule slot is now automatically assigned to that technician's schedule at the time selected.

### What I tested

I followed the exact flow from the ticket description — creating a Work Order straight from a technician's time slot on the Schedule and then checking whether it lands on that technician's schedule.

| **#** | **Check** | **Result** | **Notes** |
| --- | --- | --- | --- |
| 1 | Create a new Work Order directly from a technician's time slot on the Schedule. | **PASSED** | Clicked Michele Munoz's 10:00 AM slot > New Work Order > filled customer + asset > Save. WO S-15890 was created. |
| 2 | The Work Order automatically appears on that technician's Schedule at the selected date/time. | **PASSED** | S-15890 appeared on Michele Munoz's own row at 10:00 AM immediately, with no manual re-assignment. |
| 3 | Confirm it is not a one-off — repeat on a different technician and time. | **PASSED** | Repeated on Larry Collins's 3:00 PM slot: WO S-15889 appeared on his row at 3:00 PM. |
| 4 | Confirm the schedule assignment is real (the shift is genuinely tied to the technician). | **PASSED** | The Schedule board shows the new shift keyed to the technician's own staff id, at the exact start time picked. |

### Evidence

Before and after, on Michele Munoz's 10:00 AM slot. Left/top: the slot is empty. Right/bottom: after creating a New Work Order from that slot, it appears on her schedule at 10:00 AM.

![](blob:https://media.staging.atl-paas.net/?type=external&localId=null&id=&&collection=&height=null&occurrenceKey=null&width=null&__contextId=null&__displayType=null&__external=false&__fileMimeType=null&__fileName=null&__fileSize=null&__mediaTraceId=null&url=https%3A%2F%2Fraw.githubusercontent.com%2Fbilalmuzamil-sketch%2FManual-test-Cases%2Fclaude%2Fheic-upload-iphone-test-sz7h5p%2Fbuild%2Fsv9519-schedule-2026-08-27%2Fevidence%2FEX-schedule-autoassign.png)
---

### Technical details for developers

* **Environment:** sv9519.qa.shopview.com, build v26.35.5-92c05c7, org Staging Heavy Duty – 9919. Tested 27 Aug 2026.
* **Fix behaviour:** The New Work Order create call now carries the slot context — POST /api/work-orders/create with "scheduled_start":"2026-08-27T16:15:00.000Z" and "assigned_staff_id":"4d18c4ef-…" (Michele Munoz's schedule row) -> 201. The schedule shift is created server-side; no separate manual assign call is needed.
* **Verification:** GET /api/schedule/board returns a shift { staffId: 4d18c4ef-… , startsAt: 2026-08-27T16:15:00Z, endsAt: 17:15:00Z, workOrder: S-15890 }. The staffId matches the data-staff-id on Michele Munoz's Schedule row. Same match confirmed for Larry Collins (staffId 3db75ce4-…, 21:15Z) with WO S-15889.
* **Heads-up (not a defect):** The create payload's legacy "tech_assigned_id" stays null — that is the WO lead-technician field, separate from the schedule shift. The schedule assignment travels via assigned_staff_id + scheduled_start, so a check on tech_assigned_id alone would look wrong even though the assignment is correct.
* **Test data:** Customer Aacastle Services, asset 2015 Valley HD 800 T/A (VIN 5406484AKAKAKKA). Work Orders S-15890 and S-15889 left on the branch as evidence.


--- attachments ---
intercom-conversation-215475652652538.txt

========== SV-9527 [Story] Open updated 2026-08-26T14:11:04.498-0500 parent None
Schedule color codes: tie color codes to work order conditions so colors update automatically
--- description ---
## Reported By

**Customer:** Cody

**Email:** [noreply@notifications.hubspot.com](mailto:noreply@notifications.hubspot.com)

**Source:** [Intercom](https://app.intercom.com/a/apps/u6fon4u9/inbox/inbox/conversation/215475657387637)

## Summary

Tie schedule color codes to work order conditions so the colors update automatically.

## Problem Statement

Not stated in the conversation.

## Proposed Solution

Provide an ability to tie the schedule color codes to a condition on the work order (examples given: waiting for parts, canned line, service advisor) so the color codes act automatically based on the connected condition.

## User Impact

Users would benefit from schedule colors reflecting work order conditions automatically based on the connected condition; this reduces manual syncing of colors to work order status/fields. Not stated in the conversation how this appears in the UI.

## Customer's Own Words

\> Ability to tie the schedule color codes to a condition on the work order (waiting for parts, canned line, service advisor etc) so the color codes act automatically based on the connected condition

\> Schedule color codes: tie color codes to work order conditions so colors update automatically

---

\*Posted by ShopView PowerTools\*

\*PowerTools submitter: Mike Freeman (mike.freeman@shopview.com)\*
--- comments ---
[2026-08-26 Ryan Fyfe] Created despite a suspected duplicate of SV-6799.

Reason given: Totally different.
--- attachments ---
intercom-conversation-215475657387637.txt

========== SV-11774 [Story] Open updated 2026-10-26T13:05:25.528-0500 parent None
Allow the Same Work Order to Appear Under Multiple Technicians in Board View
--- description ---
## Reported By

**Customer:** Neal Ogle

**Company:** Bomber Gals Garage, LLC

**Email:** [nealogle@gmail.com](mailto:nealogle@gmail.com)

**Number of Users:** 12

**Source:** [Intercom](https://app.intercom.com/a/apps/u6fon4u9/inbox/inbox/conversation/215476521395308)

## Summary

The customer operates a shop where multiple technicians frequently work on the same Work Order simultaneously. Certain jobs require two or more technicians for safety reasons, and these technicians may have equal responsibilities without a designated lead.

The customer would like to assign the same Work Order to multiple technicians and have it appear under each assigned technician in Board View.

**Requested Functionality:**

* Allow multiple technicians to be assigned to the same Work Order.
* Display the Work Order under each assigned technician in Board View.
* Support equal technician assignments without requiring a lead technician.
* Allow technicians to work on the same Work Order simultaneously.

**Business Impact:**

This would help shops accurately schedule collaborative jobs, improve technician workload visibility, and accommodate jobs requiring multiple technicians for safety or operational reasons.

\>

---

\*Posted by ShopView PowerTools\*

\*PowerTools submitter: Mike Freeman (mike.freeman@shopview.com)\*
--- comments ---

--- attachments ---
intercom-conversation-215476521395308.txt

========== SV-11914 [Story] Open updated 2026-11-26T12:27:13.675-0500 parent None
Include Service Row Jobs in Daily Scheduled Workload
--- description ---
## Reported By

**Customer:** Earl Mefford

**Company:** Brighton Truck Parts & Service

**Email:** [earl@brightontruck.com](mailto:earl@brightontruck.com)

**Number of Users:** 6

**Source:** [Intercom](https://app.intercom.com/a/apps/u6fon4u9/inbox/inbox/conversation/215476597028228)

## Summary

Allow jobs placed in the Scheduler's **Service Row** to contribute to the overall daily scheduled workload, even when they have not yet been assigned to a technician.

### Current Behavior

Jobs placed in the Service Row do not contribute to the daily scheduled-time calculation in the same way as jobs assigned to technicians.

As a result, the Scheduler does not accurately reflect the shop's total booked workload.

### Current Workaround

The customer has created a dummy technician named **"Booked"** and assigns unassigned jobs to this technician so their estimated hours are included in the daily scheduled workload.

Ideally, these jobs should remain in the Service Row and count toward scheduled hours without requiring a dummy technician.

### Requested Functionality

* Include the estimated hours of Service Row jobs in the overall daily scheduled workload.
* Allow jobs to remain unassigned while still contributing to total booked hours.
* Automatically update scheduled totals when jobs are added, removed, modified, or reassigned.
* Prevent double-counting when jobs are moved from the Service Row to an individual technician.
* Keep unassigned workload separate from individual technician utilization.

### Example Scenario

A shop has:

* **21 hours** of work assigned to technicians.
* **10 hours** of additional booked work in the Service Row.

**Current Behavior:** The daily scheduled workload shows 21 hours.

**Expected Behavior:** The daily scheduled workload shows **31 hours**, including the 10 hours of unassigned work.

### Business Impact

This enhancement would improve scheduling accuracy, provide better visibility into the shop's total daily workload, and eliminate the need to create dummy technician accounts to account for unassigned jobs.

### Acceptance Criteria

1\. Service Row jobs contribute to the overall daily scheduled workload.

2\. Jobs remain unassigned until a technician is selected.

3\. Moving jobs between the Service Row and technician rows does not duplicate scheduled hours.

4\. Scheduled totals update automatically when jobs are added, modified, removed, or reassigned.

5\. Unassigned work does not artificially increase individual technician utilization.

## Customer's Own Words

\> It would be nice it the jobs dropped in the service row counted against scheduled time

---

\*Posted by ShopView PowerTools\*

\*PowerTools submitter: Mike Freeman (mike.freeman@shopview.com)\*
--- comments ---

--- attachments ---
intercom-conversation-215476597028228.txt

========== SV-13106 [Story] Open updated 2026-11-26T12:27:11.841-0500 parent None
Allow Color Coding of Work Orders for Bay Assignments and Workflow Statuses
--- description ---
## Reported By

**Customer:** Shane Cornish

**Company:** Northern Trailer and Truck

**Email:** [shanec.northern@gmail.com](mailto:shanec.northern@gmail.com)

**Number of Users:** 8

**Source:** [Intercom](https://app.intercom.com/a/apps/u6fon4u9/inbox/inbox/conversation/215476940130659)

## Summary

The customer would like the ability to **assign different colors to Work Orders** to visually communicate important information such as bay assignments, parts availability, and workflow status.

Currently, the customer wants a faster way to identify where vehicles should be placed and communicate instructions to staff without having to open each Work Order individually.

Color coding would help the team organize vehicles based on technician assignments, vehicle size, available bays, and parts readiness.

### Current Behavior

* Work Orders are displayed in the Work Order list without user-configurable color coding for bay assignments or custom workflow indicators.
* Staff must open Work Orders or communicate separately to determine where a vehicle should be placed.
* The customer cannot assign custom colors to visually distinguish Work Orders based on operational needs.

### Requested Functionality

Allow users to assign colors to individual Work Orders, with optional customizable labels.

**Examples of Color Coding:**

ColorExample DesignationBlueBay 1GreenBay 2YellowWaiting on PartsPurpleParts Received / ReadyOrangeLong Vehicle / Large Bay RequiredRedUrgent / Priority Work\*These are examples only. Businesses should be able to customize the colors and their meanings.\*

### Suggested Features

**1. Manual Work Order Color Selection**

* Allow authorized users to select a color for a Work Order.
* Display the selected color in the Work Order list.
* Make the color visible to technicians, service advisors, and other relevant staff.

**2. Custom Color Labels**

* Allow shops to create their own color categories.
* Assign meaningful labels such as Bay 1, Bay 2, Waiting on Parts, or Ready for Service.
* Manage these labels through a centralized settings page.

**3. Bay Assignment Visibility**

* Use colors to communicate where vehicles should be positioned.
* Help staff determine which bay is suitable based on vehicle size, technician assignment, or job requirements.
* Display the designation without requiring users to open the Work Order.

**4. Parts Status Indicators**

* Allow shops to distinguish Work Orders waiting for parts from those where parts have arrived.
* Optionally support automatic color updates when the relevant parts status changes.

**5. Filtering and Sorting**

* Allow users to filter or sort Work Orders by assigned colors or labels.
* Make it easier to locate vehicles assigned to specific bays or awaiting parts.

### Customer Use Case

The customer manages vehicles of different sizes and needs to coordinate which bays should be used based on the assigned technician, vehicle length, and available workspace.

They would like to use color coding to quickly communicate these decisions to staff.

For example, a large vehicle requiring a specific bay could be assigned a particular color, making its placement immediately clear to the team.

The same feature could help identify vehicles awaiting parts or ready for the next stage of work.

### Expected Behavior

* Authorized users can assign a color or custom label to a Work Order.
* Assigned colors are visible directly in the Work Order list.
* Staff can understand bay assignments or workflow indicators at a glance.
* Color assignments can be changed as the Work Order progresses.
* Businesses can configure colors according to their own workflow.

### Customer Impact

* Improves communication between service advisors and technicians.
* Makes vehicle and bay assignments easier to manage.
* Helps staff identify Work Orders waiting for parts.
* Reduces unnecessary communication and confusion.
* Improves shop organization and workflow efficiency.
* Makes it easier to manage large vehicles and specialized bay requirements.

### Acceptance Criteria

1\. Authorized users can assign a color to individual Work Orders.

2\. Selected colors are clearly visible in the Work Order list.

3\. Businesses can configure custom labels associated with colors.

4\. Colors can be updated or removed at any time.

5\. Staff with appropriate access can view the assigned colors.

6\. Existing Work Order statuses remain unchanged.

7\. Users can filter Work Orders by custom color or designation.

8\. Optional automatic color updates can be configured based on parts or workflow status.

### Expected Outcome

Provide a flexible visual organization system that allows repair shops to quickly identify Work Order bay assignments, parts availability, and workflow priorities through customizable color coding.

### Customer Statement

"I would like a way to Color code work orders to be able to see things like Bay Designations, Parts Waiting, Parts Received, etc.

If we could color code the work order I could use it to signal my staff of which bay I want things put in depending on the tech, length of vehicle etc."

## Customer's Own Words

\> I would like a way to Color code work orders to be able to see things like Bay Designations, Parts Waiting, Parts Received, etc

\> If we could color code the work order I could use it to signal my staff of which bay I want things put in depending on the tech, length of vehicle etc

---

\*Posted by ShopView PowerTools\*

\*PowerTools submitter: Mike Freeman (mike.freeman@shopview.com)\*
--- comments ---

--- attachments ---
intercom-conversation-215476940130659.txt

========== SV-13164 [Task] In Progress updated 2026-11-26T12:27:10.859-0500 parent None
Sync schedule colors onto work orders (PoC)
--- description ---
PoC: work orders show the color of their schedule block.

What's included:

* Schedule → View options: new toggle "Show colors on work orders" (off by default, saved per browser for now).
* List, Tech and Board views show the color of the work order's nearest shift: a stripe on the left plus a gradient. Add ?marking=stripe to the URL to see the stripe only, ?marking=gradient to switch back.
* New shifts are neutral instead of blue, including New Work Order created from a schedule cell.
* List rows show a ⋯ menu on hover: Assign/Reassign lead technician, Unassign, Change color.
* Color pickers (shifts, events, Change color) show the 10 PRD colors: Blue, Green, Red, Yellow, Purple, Orange, Pink, Gray, Brown, Light Blue.
* Dark mode surfaces and table separators aligned with the design system.

How to test:

1. Schedule → View options → turn on "Show colors on work orders".
2. Open Work Orders: scheduled work orders show their schedule color.
3. Hover a row → ⋯ → Change color → pick a color → it updates on the list and on the schedule.
4. Create a work order from a schedule cell → its block is neutral and the work order has no color.

Not production-ready: the setting lives in the browser, the colors come from the schedule (±31 days), Red/Orange/Brown aren't in the server's color list yet.
--- comments ---

--- attachments ---
