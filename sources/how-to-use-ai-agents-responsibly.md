# How to Use AI Agents Responsibly

We are currently embroiled in a technological revolution that is quickly changing the way that work is done and how human beings interact with machines. And those with foresight have the wisdom to ask, how do we use these tools responsibly? What tools should we use? What precautions should we take?

There are many valid answers and it is quite likely that those answers will change over time. The following is a proposal for one way that I have personally used to develop several projects over the past few months in my spare time. 

# RECL – Requirements-Execution-Check-Loop

Before I even get into the details of what tools to use and how, we should address one of the central problems that need to be addressed: how do we keep the AI in line? 

*The danger lies not in the machine itself but in the user's failure to envision the full consequences of the instructions he gives to it.[^1]*

The solution to the “failure to envision the full consequences” is to have a rigorous methodology that governs the user and the tool. The one I’ve been experimenting with over the past months was termed RECL by [Matthew Harrison](https://hairysun.com/pages/about.html),[^2] a Python educator.

# Models, Harnesses, Tools

Effectively, the only tool that we would need to start using AI successfully today is called an agent harness. This comes in many forms, but they’re all effectively the same. They’re a way to consistently interact with an LLM. There are four types: 

* A traditional app, which is an icon on your desktop that opens a dedicated window to the AI harness (Claude Cowork, Codex)   
* An IDE extension that one downloads through VSCode and accesses it as a pane in the IDE (Claude, Codex, Copilot, Gemini Code Assist)  
* An IDE variety where a modified IDE is used as the harness (Cursor, Gemini Antigravity)  
* And the most direct way to access an AI, the Command Line Interface (CLI) tool, which is accessed in the terminal of a person’s computer (Claude, Codex, Copilot)

There is not a great deal of distinction in the names of these tools because in many ways, they’re the same, they all allow you to interact with the AI and instruct the AI to interact with your computer. 

I prefer the CLI tool because it is the most direct way to interact with AI. Because contemporary AIs are effectively very complicated tools for generating text, they dovetail very nicely with the terminal, which is a text-based method of interacting with a computer. 

Amusingly, I have—with my own eyes—seen a great deal of focus on graphical user interfaces (GUIs) at Pycon2025 such as websites and desktop applications get almost completely supplanted by textual user interfaces (TUIs) at Pycon2026. History is cyclical.

But the real question that people want to answer is which one?

The true, but frustrating answer is it doesn’t matter. The so-called frontier models are all about as good as one another for most tasks and the differences between them only become obvious when stretched to theoretical limits. For general office work, any model will do.

# R – Requirements

You need a plan. For many people, this is a problem. The impulse to just begin working and hacking away at something and figuring out what you really want while you are doing the work is seductive. But this is where the AI can quickly get out of hand. 

## Making a PRD

Fortunately, AI makes creating a plan quite easy. The first step in any project is to ask the AI to create a plan in the form of a PRD.md file (a plain text file in the markdown style that is preferred by AI and web developers alike). It also helps to instruct the AI to ask you questions about your project until you agree on what is to be done. Here’s a good prompt for doing this:

I want to translate this SAS code into Snowflake. Write a PRD.md. Interview me relentlessly about every aspect of this plan until we reach a shared understanding. Walk down each branch of the design tree, resolving dependencies between decisions one-by-one.

The resulting document should be examined and read closely. Changes or elaborations can be submitted to the AI to expand or clarify the plan in the PRD.

## Making a Task List

The Next step is to create a task list for the AI to follow. Projects often span multiple days and as such it is helpful to have a document that shows where one is in the process. Here is a good prompt for creating the task list:

Create a markdown file TASKS.md that has small specific tasks to implement the PRD. Use TDD to develop all features. ASAP create a minimal vertical implementation so we can ensure it is working. Each task should have a unique ID, a checkbox \[ \] to track completion. Group them so that multiple agents can work on them in parallel if desired.

Some clarifications:

* What is TDD?

  * Test Driven Development (TDD) is a software engineering discipline that helps ensure consistent and reliable code. Imagine a feature for an application that returns today’s date.

    * A test is written for a feature that checks if the feature returns today’s date. The test runs and fails.

    * The feature is written to return today’s date.

    * The test run again, but this time it passes.

  * This might seem strange, but it is very useful when you need to make changes to code later. It ensures that you don’t accidentally cause side effect problems when you make changes.

  * Analysts are unfamiliar with this practice, but they don’t really need to be intimately familiar with how it works. They just tell the AI to do it, and it strengthens the quality of their code instantly.

* What is a Minimal Vertical Implementation

  * This is the code’s skeleton. It’s just a bare outline of what’s going to be built and filled out later.

* What does it mean for multiple agents to work in parallel?

  * Optionally, someone can spawn multiple instances of an AI to work on different parts of the project. When starting out, it’s a good idea to work linearly. 

## Making an AGENTS.md file

Also, it’s a good idea to have an AGENTS.md file. This file is fed into every prompt and contains standard programming practices for the agent to follow as it works. Here’s an example

prime directive: don't do anything you're unclear about ask me about it.  
use uv  
run python tools with uv run python  
do not edit pyproject.toml dependencies directly  
use uv add LIB or uv add \--dev LIB  
use pytest to implement tdd  
use pytest fixtures in conftest.py to DRY  
use ruff to lint  
use ty to typecheck  
use prek for precommits  
use logging to help ai debug  
do not hide or wrap errors.

You could copy and paste this into your AGENTS.md file and it would instantly lead to better code, but what are these things?

* prime directive: don't do anything you're unclear about ask me about it.  
  * Asking the AI to ask you questions adds a powerful angle of control over its operation. You are much more involved in its operation, which is a good idea.  
* use uv  
  * When we write code we’re building on a corpus of work that people have been compiling for decades. We use libraries that other people have published to get closer to our preferred end state like pandas or numpy. Often, the list of libraries that we need to use gets quite long and it must be managed. Additionally, when we hand code off to others, they need to know which libraries they need to have installed to run the code. uv is a great tool for doing this.   
* run python tools with uv run python  
  * This just ensures that when the agent runs a bit of code on your behalf that it wraps everything in the uv environment.  
* do not edit pyproject.toml dependencies directly  
  * This is where the list of libraries (called dependencies) is kept. Here, we tell the AI to not edit this file…  
* use uv add LIB or uv add \--dev LIB  
  * …rather than edit the pyproject.toml file, use these commands to modify the dependency list using the uv library.  
* use pytest to implement tdd  
  * pytest is a library for writing tests. The TDD process was already discussed above.  
* use pytest fixtures in conftest.py to DRY  
  * DRY means “Don’t Repeat Yourself”. So, say you wanted to test a function so that it handled a bunch of different values (1,0,”A”,10000,”Banana”,”January 1, 2000”,-1…) you could write a different test for each value, but that would be very repetitive. Alternatively you could write one test and feed in a data object that would feed each value in. This data object is called a fixture.  
* use ruff to lint  
  * Linting is like spell-check for code.  
* use ty to typecheck  
  * Data has “type”, which is something that helps a computer understand how to use the data. A number is a type. A bit of text is another type. When you write code, a function will return some bit of data and a different function may use the first function to return a different bit of data. But the second function will expect the first to return a certain type of data and if it doesn’t it’ll fail. So, by using typechecking, you’re making sure that as data is getting passed back and forth the data types all agree. This significantly reduces the number of errors that occur when the code runs.  
* use prek for precommits  
  * In the GIT version control system a commit is a save point in the code. It is an intentional snapshot of the code. A pre-commit hook is a test that runs before a commit is created to ensure that the code works and has as few bugs as possible. You should use GIT for your version control. Its how you can magically rewind if the AI gets out of hand and you have to start over again.  
* use logging to help ai debug  
  * Logging is the practice of writing descriptions of how the code works to a file. It’s commonly used by analysts using Python in the form of print() statements. This is slightly more sophisticated.  
* do not hide or wrap errors.  
  * The AI might decide that you are uninterested in the details of errors, but as the person who is responsible for the operation of this machine, you do want to know the details of the errors that occur while you’re developing code.

# E – Execute

Now we have three documents in our repository and we’re ready to get started\! Here’s a good prompt for that:

Work on the next tasks. Check them off as completed. Stop if you have questions.

Notice how this is another point on which we tell the AI to ask questions. Encouraging it to do so will give us much better results.

What does this look like? The AI is going to do a lot of stuff. It’s going to 

* Create files  
* Write code  
* Write documentation   
* Ask you questions  
* Run commands in the terminal

This leads us into the next part.

# C – Check

It is essential that the user checks the work that the AI is doing. “Trust, but verify”, is a Russian proverb that really applies here. This is probably the most important step in the entire process and is often overlooked when people use AI agents. 

*A computer can never be held accountable, therefore a computer must never make a management decision.[^3]*

Sometimes people imagine the AI revolution as one person with a swarm of agents doing work for them and that the need for human intervention is unnecessary. The problem with this kind of thinking is that it ignores an essential responsibility of an employee: accountability. 

In any organization of human beings to achieve a common goal, two things are shared, work and accountability. However, as humans are removed from this organization work and accountability is concentrated. The AI revolution enables people to potentially handle limitless amounts of work, but ever-increasing quantities of accountability is a difficult and stressful prospect. 

Frankly, as powerful as the AI agents are, they are not infallible. AI hallucinations are real and you need to deal with them when they come up. But that’s not so different from what we’ve been doing in business since the dawn of time.

Jonathan Nichols, an Esteemed Engineer at Sirius/XM, who is an avid user of AI agents, told me:

*Imagine you just hired a junior developer. He just got out of school and he knows everything there is to know about writing code, he’s terminally online so he’s got an encyclopedic knowledge of pretty much everything, and he’s unbelievably fast. That’s the ai agent. But he’s still a junior developer\! He’s green as a spring sapling. He doesn’t have the practical experience of the real world. You wouldn’t trust some kid right out of school with refactoring your entire codebase without real supervision, so why would you trust the AI agent to do that unsupervised?*

# L – Loop

The final step in the RECL process is to do steps R, E, and C again. 

There is a kind of sickness that afflicts new users of AI technology. It’s the mistaken belief that the AI is going to do whatever task it is assigned perfectly on the first go. I’ve started calling this sickness the One-Shot Fever.

The fact is that trying to get the AI to do everything right on the first attempt is impossible. It’s going to make weird decisions, it’s going to write code that’s clunky, it’s going to miss some details. What’s more, *you* will make mistakes. You will forget to tell the AI to do something, you’ll accidentally impede it by trying to guide it too sternly, you will decide that you made a poor decision.

But it’s okay\! The challenge is to recognize this as part of the process and not get seduced by the One-Shot Fever. 

# Other Topics

I’d like to use this space to address some concerns and discussions that I’ve heard about the adoption of AI agents at work and elsewhere.

## Using GIT Version Control

Regardless of what kind of code you’re writing (Python, SAS, SQL, VBA, JavaScript, et cetera) you should be using GIT for version control. It’s an international standard and in the past twenty years has consumed over 90% of the version control system market share. 

The use of AI tools makes it even easier to use and the benefits are massive:

* Code is redundantly backed up  
* Rolling back code to more stable states is easy  
* Quality control review is built into the system  
* Makes deployment to DevOps teams much easier  
* Accountability is baked into the system

There are only a few things someone needs to do to start reaping the benefits of GIT version control:

1. Set up a single folder (or, in GIT parlance, a repository or repo) per project.  
2. Tell the AI agent to regularly commit and submit pull requests.

The panic of code not working and trying to find a deprecated copy that someone thinks works will be a thing of the past. 

## Monitoring Token Usage

One of the metrics for understanding how your AI tool is operating is token usage. A token is a unit of data for AI models. Basically, you can see how hard the AI is working on a problem by seeing how many tokens it consumes. 

An apt analogy is to compare it to a tachometer in a car. When operating a manual transmission, there’s a certain RPM range that’s appropriate for the operation of the vehicle. Too little and you’ll never get to your destination on time. Too fast and you’ll waste fuel and increase wear on your engine.

The same thing applies when using an AI agent. There is an optimal rate of token consumption. Too few and there’s lost opportunity. Too many and you’re being wasteful. 

In the consumer market of agentic tools, the optimal rate is naturally defined by the rate limits set by the tool’s provider. Typically, a certain number of tokens per a period. 

However, in the business setting, companies are typically set up with keys that are unbounded. This leads to trouble. Perhaps you have a particularly ambitious, but not too savvy analyst who, when given access to the tool, feeds the AI a whole database of tables and has it generate a dozen reports in a few days and at the end of the month the bill is astronomical. 

It’s a perfectly reasonable thing to want to put rate limits on usage of the agentic tools. Rate limits also encourage good practices. Because with a rate limit, if a person tries to dump an entire database table into the AI, they will quickly eat up all their tokens. To go back to my analogy, they’re red lining their car’s engine. 

So, they will not be able to load database tables into the AI, which is a good thing. It’s a much better idea to use the AI to write code that will access the database. It gives you more control over the product as well. 

## The Unsuitability of No Code Solutions

John Steinbeck, said, “The discipline of the written word punishes both stupidity and dishonesty.” I think this quote is particularly relevant in the discussion of whether a person should embrace code or reject it. 

The fact is that AI, contrary to what was widely predicted by science fiction, is a lot more human than anyone really expected. Its attempt at imitating humans is so faithful because it shares many of our attributes. Chiefly among these is a skill that one could argue defines humanity, i.e.: it can lie.

As I discussed previously, our responsibility is to be accountable for the work that AI produces under our guidance. It is difficult to do this if the product of the collaboration is obscured from view as it might be in a no-code tool. 

Full understanding of the syntax of the code is not necessary. After all, you can ask the AI to explain whatever it has written for you. But if you hide the code and details of the solution behind a hermetically sealed box what you are really doing is hiding from the responsibility you have to understand what your tool is making.

The world is moving inexorably to a future where computer programming languages will become ever more relevant as a professional skill. At various points in human intellectual history there have been attempts at inventing an unambiguous and logical language to unite the world. No one seriously speaks Esperanto or Lojban, but Python is in many ways the intellectual bridge between us and machines. I think it is worth it to encourage people to expand their skills and not shy away from this powerful opportunity.

[^1]:  Neal Stephenson’s [*In the Beginning Was the Command Line*](https://web.stanford.edu/class/cs81n/command.txt) 1999

[^2]:  Matthew Harrison *Professional Python: From Vibes to Verification Ship Better Software* 2026

[^3]:  IBM Management Training Manual 1979