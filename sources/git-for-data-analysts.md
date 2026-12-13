# Git for Data Analysts

1. What is GIT and Why is it Important?  
   1.   
2. Organizing GIT  
3. The Development Workflow  
4. The Pipeline Workflow

GIT is a code version control system. It’s a very powerful and flexible system. I thoroughly believe in its application for analytics teams.

I have prepared some materials for today, but I’d mostly like to use those as jumping-off points to have a more general discussion about the use of GIT on our team. 

I’ve personally used GIT in several different modes including for content management, maintaining private code I had no interest in sharing, researching the code development process, maintaining code repos among several people in a team, and deploying code to production.

The flexibility of GIT means that people often have a hard time beginning to use it because they struggle to find a direction or paradigm to adopt, but I maintain that it is this flexibility that is a great strength.

Today, we’ll discuss some topics that I believe are particularly salient to data analysts. 

I choose my words very carefully because of my experience. The way that the IT department has set up their GIT instance is very specific to their workflow and I do not think that that solution is appropriate for data analysts.

* Organizing a code library  
  * Distributed  
  *   
* Access control  
* Development workflow  
* Production Pipeline workflow

# What Is GIT and GITLAB?

At the risk of sounding pedantic, GIT and GITLAB are distinctly different things and they provide different features at different times, but for the sake of today’s session, we can more or less consider them the same.   
GIT is a version contr

# Organizing A Code Library

A collection of code may be termed a library, and for any team, the organization of their code library is an important thing.

GIT helps here in a variety of ways:

- GITLAB groups give a team a centralized place to find code projects for the team  
- GIT distributes 

# The Five Ws of GIT

## What is Git?

Git is a version control system. It helps developers manage their code in projects or “Repositories”.

It has a lot of other features too, which can be very helpful to analysts. 

At the risk of being pedantic, there is a distinct difference between Git and GitLab, but for the purpose of this presentation, I’m going to use Git to refer to both.

## Why am I supposed to use Git?

Git has an almost universal monopoly over code versioning systems on the planet and its flexibility and power are what give it this edge. 

Not only does it give you a common language you can use with other coding professionals, but it grants you access to powerful tools available in the Git ecosystem:

* Rollback  
* Nothing’s ever lost  
* Accountability  
* Collaboration  
* Peer Review  
* Automation  
* Documentation  
* Knowledge Base

## Who is supposed to use Git?

All members of a team would potentially use Git

* Analysts would develop and contribute code to Git repositories as part of their daily workflow.   
* Managers would review and approve code developed by analysts as part of the merge request workflow.  
* Partnering teams could access code safely through Git and contribute to the codebase using the merge request workflow.  
* The production deployment process would use git to receive code from developers and  then manage the deployment of that code.

## When am I supposed to use Git?

Git’s usefulness is magnified with its continued and reliable use. 

I think that treating it as a deployment pipeline tool only would put analyst teams at a great disadvantage.  

Sharing code is an especially powerful use case for git and is considered extremely safe. 

## Where am I supposed to use Git?

The development workflow is a process that occurs on a person’s local machine. They can interact with the workflow using the built in GUI in 

* VSCode,   
* SAS Enterprise Guide,   
* Snowflake,   
* Workbench or almost any other IDE imaginable.

When publishing code so that it might be shared with teammates, or partnering teams such as the team that manages the deployment pipeline, we would use GITLAB, which in the parlance of the Git system, is a remote. Gitlab helps us manage things like 

* Access permissions  
* Merge requests (formalizing contributions to the code base)  
* Sharing code safely  
* CI/CD (production deployment)


## How am I supposed to use Git?

Let’s say that we start from the very beginning of a typical data analyst request and outline the whole process to production deployment.

I’ve just been hired as an analyst and on my first day, I’m told that I’ve been assigned a ticket to update a dataset that’s used by a Tableau dashboard with a new column. 

In my team’s *GitLab group*, I find the *project* (let’s call it Purple) and *clone* the *repository’s* *main branch* to my *local* machine. Now I have an exact copy of the Purple project that is currently in production, replicated on my machine.

How do I know that my copy is identical to the production copy? Because we know that the *CI/CD process* used by the deployment team uses the *production branch* in GitLab as their source code.

To ensure my changes are isolated from the official version of the project, I create a new branch that I’ll call “dev”.

On my local machine, I make some changes to a few different files and test my changes to make sure they work. I use the development workflow: 

* I save my changes to my hard drive   
* I stage my changes to be added to the Git repo  
  * In essence, a git repo is just a folder on your computer that has a special file that contains metadata about how the repository is supposed to be managed.  
* I commit my changes to the git repo  
  * This moves the changes from just being saved in the folder on your hard drive to being officially included in your version of the git repo.  
* I push my dev branch to the remote  
  * This publishes the changes I made to GitLab for other people to see.

Satisfied that my work is ready, I put in a merge request with the maintainer of the repo, in this case that would be my manager. I set up the merge request in GitLab and my manager is notified. He can peruse my changes in GitLab and then choose to approve or reject my code changes. 

If he rejects my changes, I can continue to make changes and follow the development workflow above until he accepts my changes.

Upon acceptance of my changes, my manager will *merge* the changes, which will make my changes the new version of the main branch. 

The next step is the production pipeline, and this is mostly speculation as the workflow has not been fully determined as of this time. 

I imagine the way it will work is that we’ll have a production branch that we’ll submit a merge request for and the workflow will be similar to the merge request workflow between an analyst and their manager.