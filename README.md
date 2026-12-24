# Lemongrab.

### A collaborative task and project management application on python django

Imagine a system where:

- A user creates a team.
- Other users join that teams.
- The teams contains multiple projects.
- Each project contains tasks.
- Tasks can be assigned to team members.
- Members discuss tasks, change their statuses, and track progress.
- Managers control access and monitor the work.

For example:

Team: DevTools Academy

- Project: Website redesign
- Project: Admin panel
- Project: Documentation

Inside Website redesign:

Task	Assigned to	Status
Create homepage	Alex	In progress
Design login page	Maria	Review
Implement navbar	John	Done
Fix mobile layout	Alex	To do

The interesting part is everything happening around these records: who can modify them, how they're connected, what happens when someone changes something, and how the application enforces its rules.

---

### Functionalities to implement

there's going to be eight modules.

**Module 1** — User accounts and authentication \

Essential \

Users should be able to: \

- Register an account.
- Log in and log out.
- Edit their profile (username, email, first name, last name, avatar).
- Change their password.
- View their own profile.
- View other members' public profiles.

Additional functionality: \

- A user can belong to multiple teams.
- A user can be invited to a team by another member.
- A user can leave a team.
- A user cannot simply access another user's private information by changing an ID in the URL.

to learn: Django authentication, custom user model considerations, forms, authentication decorators/mixins, and object-level access restrictions. also learn custom authentication; jwt authentication.

I'd recommend deciding whether to use a custom user model before starting migrations. It's easier to make that decision now than to change it later.

**Module 2** — Teams and memberships \

Essential \

A team is a shared workspace. \

Users can create teams and invite other users to join them. \

Each team has: \

- Name
- Description
- Creation date
- Owner
- Members

but membership is not just a connection between a user and a team. It has its own properties. \

For example, consider these memberships: \

User	Team	Role
Alex	DevTools Academy	Owner
Maria	DevTools Academy	Manager
John	DevTools Academy	Member
Alex	Design Studio	Member
Alex has different permissions in different teams.

You should create a separate Membership model connecting users and a team. \

Suggested roles: \

- Owner: Full control over the team.
- Manager: Manages members and projects.
- Member: Participates in projects and works on tasks.

Rules to implement: \

1. Only the owner can delete a team or transfer ownership.
2. Managers can invite members and remove ordinary members.
3. Members cannot modify team settings.
4. A user can only see team they belong to.
5. A user cannot assign someone to a project if that person doesn't belong to the team.

to learn: Many-to-many relationships, through models, role-based permissions, queryset filtering, and authorization. \

**Module 3** — Projects \

Essential \

team can contain multiple projects. \

A project should have: \

- Name
- Description
- Team
- Creator
- Creation date
- Deadline
- Status
- Project members

Possible statuses: \

- Planning
- Active
- On hold
- Completed
- Archived

Functionalities: \

- Create a project.
- Edit project information.
- Archive and restore a project.
- Delete a project (with appropriate restrictions).
- View all projects in a team.
- Filter projects by status.
- Search projects by name.
- View project details and its tasks.

Here's another important feature: project membership. \

Not every member of a team necessarily participates in every project. \

For example, a team might have 20 members, but a particular project has only 5 participants. \

Create a ProjectMembership model connecting users and projects. \

You can also give project members roles: \

- Project manager
- Developer
- Viewer

For the initial version, you can reuse the team roles and introduce project-specific roles later. \

**Module 4** — Tasks \

The core module

This is where most of the application logic will live. \

A task should have:

Field	Description
Title	Task name
Description	Detailed explanation
Project	Parent project
Creator	User who created it
Assignee	User responsible for it
Status	Current state
Priority	Importance
Due date	Deadline
Created at	Creation timestamp
Updated at	Last modification

Suggested statuses: \

- Backlog
- To do
- In progress
- In review
- Done
- Cancelled

Suggested priorities: \

- Low
- Normal
- High
- Critical

Basic functionality: \

- Create tasks.
- Edit tasks.
- Delete tasks.
- Assign tasks to members.
- Change task status.
- Change priority.
- Set deadlines.
- View task details.
- View tasks assigned to yourself.
- View tasks created by yourself.
- Filter and search tasks.

But don't stop there. \

Business rules \

Implement rules that the application must enforce: \

1. A task must belong to a project.
2. A task's assignee must be a member of that project.
3. A user cannot modify tasks in a project they cannot access.
4. A completed task cannot be moved back to an active state by an ordinary member (you can make this a configurable rule or allow it only to managers).
5. A task cannot have a deadline earlier than its creation date.
6. Only authorized users can delete tasks.

These rules should be enforced on the server, not just through HTML forms. \

to learn: Model validation, custom form validation, relationships, queryset restrictions, permissions, and business logic. \

**Module 5** — Comments and discussions \

Essential \

Each task should have its own discussion. \

Users can: \

- Add comments.
- Edit their own comments.
- Delete their own comments.
- View all comments on a task.
- See who wrote each comment and when.

Managers should be able to moderate comments. \

You could also introduce replies, but I'd leave nested discussions for later. \

An example: \

Task: Implement authentication
A

Alex

Today, 10:30


I've finished the login and registration pages. The backend integration is still pending.
M

Maria

Today, 11:15


Great! Please also check password validation before marking this as complete.

to learn: Foreign keys, ownership checks, related objects, and handling user-generated content. \

**Module 6** — Task dependencies \

Intermediate

This is one of the features that will make the project more interesting than a typical CRUD application. \

Tasks can depend on other tasks. \

For example: \

- Task A: Design database.
- Task B: Implement models.
- Task C: Create registration functionality.
- Task D: Implement login functionality.

Task B depends on Task A. Task C and Task D depend on Task B. \

In other words, certain work cannot start until other work is completed. \

Implement: \

- Add dependencies between tasks.
- Remove dependencies.
- Display dependencies on the task detail page.
- Prevent a task from being marked as completed if its required tasks are unfinished.
- Prevent circular dependencies.

That last rule is particularly interesting. \

For example: \

- A depends on B.
- B depends on C.
- C cannot depend on A, because that would create a cycle.

This requires more than a simple database relationship. You'll need to think about graph traversal and validation. \

to learn: Self-referential relationships, many-to-many relations, recursive logic, and complex validation. \


** Module 7** — Activity history and notifications \

Intermediate

This module introduces another important concept: tracking what happens inside an application. \

Activity history. Whenever an important action occurs, record it. \

For example: \

- Alex created a task.
- Maria assigned the task to John.
- John changed its status to In progress.
- John added a comment.
- Maria changed the deadline.

Create an Activity model with fields such as: \

- User who performed the action.
- Related project or task.
- Action type.
- Description.
- Timestamp.

Example: \

Recent activity
1. John changed task status
   
   Authentication · 10:45
   
   To do → In progress
2. Maria assigned a task to John
   
   Database models · 10:20
3. Alex created a new task
   
   Homepage redesign · 09:50

Notifications \

Users should receive notifications when: \

- Someone assigns a task to them.
- Someone mentions them in a comment (optional).
- Someone comments on a task they're involved in.
- A task deadline is approaching.
- A task they're responsible for changes status.

Implement an in-app notification system: \

- List notifications.
- Mark a notification as read.
- Mark all as read.
- Navigate to the related task when clicked.

don't need email notifications or real-time WebSockets initially. Store notifications in the database and display them in the interface. but have to learn it in the future. \

to learn: Event-driven thinking, model relationships, query optimization, and eventually background jobs. \

**Module 8** — Dashboard, search, filtering, and statistics \

Essential \

This is the module that brings the entire application together. \

A user should have a personal dashboard. \

Display: \

- Total assigned tasks.
- Tasks currently in progress.
- Completed tasks.
- Overdue tasks.
- Upcoming deadlines.
- Recently updated tasks.
- Recent activity.

For managers, also provide team/project statistics: \

- Number of active projects.
- Number of tasks per status.
- Number of overdue tasks.
- Tasks completed during a particular period.
- Workload per team member.
- Search and filtering

Users should be able to filter tasks by: \

- Project.
- Status.
- Priority.
- Assignee.
- Deadline.
- Creation date.

Also implement: \

- Search by task title.
- Sorting by creation date, deadline, and priority.
- Pagination.

to learn: \

- filter()
- exclude()
- Q()
- F()
- annotate()
- Count()
- Sum()
- select_related()
- prefetch_related()