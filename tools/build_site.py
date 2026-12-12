"""Build the course website from the lesson content defined below.

Run:  python tools\\build_site.py
Output: index.html and lessons\\lesson-NN.html

Prose is kept identical to SYLLABUS.md. Edit content here and in SYLLABUS.md together.
"""

import os
import re
import html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LESSON_DIR = os.path.join(ROOT, "lessons")

COURSE = {
    "title": "AI 10X Engineer",
    "subtitle": "A semester of engineering practice with AI agents",
    "institution": "Technion",
    "year": "2027",
    "status": "Draft, under construction",
    "updated": "2026-12-12",
    "instructors": "Delivered by Avi Salmon and Yuval Vered, Intel Israel",
}

INTRO = [
    "This course is a full semester of hands-on practice in using AI at an engineering level, the "
    "way working engineers and practical professionals actually use it. AI here is not a "
    "replacement for the engineer, and this is not vibe coding. AI is an agentic tool that "
    "magnifies engineering capability. The participant becomes, in effect, a first-line manager of "
    "AI agents: learning to delegate, direct, review and hold them accountable, while remaining the "
    "responsible engineer behind the result.",
    "Over the semester we cover the methods, workflows and techniques that make this work in "
    "practice, together with a short grounding in AI theory, from classical machine learning "
    "through to transformers, so that the tools are used with understanding rather than by "
    "imitation.",
    "The course is project based. Each topic opens with a short lecture on how the thing is done, "
    "and is followed immediately by hands-on practice. At the end of the semester every participant "
    "presents a working project in their own professional field, built on the methodology, skills "
    "and techniques taught in this syllabus.",
]

FACTS = [
    ("Course name", "AI 10X Engineer"),
    ("Course number", "TBD"),
    ("Semester", "TBD"),
    ("Credit points", "TBD"),
    ("Language", "TBD"),
    ("Format", "TBD"),
    ("Weekly hours", "TBD"),
]

REQUIREMENTS = (
    "Every participant works on their own laptop for the whole semester. The course assumes a paid "
    "AI coding assistant with a real token budget, on the order of twenty dollars per month, such "
    "as Claude Code or an equivalent service, since the practical sessions depend on running agents "
    "rather than occasional free-tier queries. Participants also install an integrated development "
    "environment, Visual Studio Code, Cursor or an equivalent, and work inside it for the rest of "
    "the course. Working in a real project, with files, a repository and a running program in front "
    "of you, is a requirement of the course rather than a preference."
)

GRADING = [
    ("Attendance", "10%"),
    ("Personal static website, assignment from lesson 2", "10%"),
    ("ESP32 hackathon result, lesson 5", "20%"),
    ("Personal project specification", "30%"),
    ("Personal project demonstration", "30%"),
]

LESSONS = [
    {
        "num": 1,
        "slug": "lesson-01",
        "title": "Introduction to the 10X engineer",
        "kind": "Lecture",
        "tagline": "The three levels of AI knowledge, and the capabilities an engineer needs above "
                   "engineering knowledge itself.",
        "body": [
            "The opening lecture sets the frame for the whole semester. It presents the three "
            "levels of AI knowledge and where a practicing engineer needs to sit on that scale. "
            "Level one is the user level: working with AI products as they are given, through a "
            "chat window or a built-in feature. Level two is the practical level: building with "
            "AI, directing agents, wiring tools and models into a working process, and judging the "
            "output as an engineer rather than accepting it. Level three is the deep level: "
            "understanding how the models themselves work, from classical machine learning through "
            "to transformers, enough to reason about what the system can and cannot do. The course "
            "is aimed at level two, with as much of level three as is needed to work at level two "
            "responsibly.",
            "The lecture then turns to the engineer. We discuss the skills and capabilities the new "
            "engineer is expected to have in the AI era, and specifically the capabilities that sit "
            "above engineering knowledge itself: framing a problem clearly enough to hand it off, "
            "delegating work to agents and verifying what comes back, judging quality and "
            "correctness under uncertainty, and taking responsibility for a result produced with "
            "tools the engineer did not write. These are the abilities an engineer has to maintain "
            "in order to stay relevant in the industry as it is now, and they are the abilities the "
            "rest of the course trains.",
        ],
        "fields": [
            ("Goal", "TBD"),
            ("Topics", "TBD"),
            ("Hands-on", "TBD"),
            ("Deliverable", "TBD"),
        ],
        "video": "VlSTGzG5CeM",
    },
    {
        "num": 2,
        "slug": "lesson-02",
        "title": "Level one, the user level",
        "kind": "Lecture",
        "tagline": "Everything anyone can do with AI tools today, and why none of it is yet "
                   "engineering.",
        "body": [
            "The second lecture covers level one in full, so that it can then be set aside. We go "
            "through the usable tricks and working methods that anyone can apply on the AI tools "
            "available today, both the free tiers and the paid ones. We run deep research properly, "
            "and we use NotebookLM to turn source material into podcasts and visual summaries. We "
            "build a personal static website and host it on GitHub for free. Time permitting, we "
            "also look at generating music, images and video, and other things of that kind.",
            "The point of the lecture is deliberately double. Everyone can do a great deal at this "
            "level, and they should: these tools are genuinely useful and worth knowing. But none "
            "of it is engineering. The lecture therefore also addresses the illusion of knowledge "
            "that level one produces, the confidence that comes from vibe coding and from output "
            "that looks finished, and the sense of expertise that follows from it. Participants "
            "should leave understanding that this level is a game, enjoyable and useful, and that "
            "it is not the standard expected from an experienced engineer working with AI.",
        ],
        "fields": [
            ("Goal", "TBD"),
            ("Topics", "TBD"),
            ("Hands-on", "TBD"),
            ("Home assignment", "Build a personal website and host it for free on GitHub."),
            ("Deliverable", "A live URL to the participant's personal site, plus the repository it "
                            "is served from."),
        ],
    },
    {
        "num": 3,
        "slug": "lesson-03",
        "title": "Skills, APIs, MCP and project memory",
        "kind": "Lecture and practice",
        "tagline": "The layer that turns a chat assistant into a working tool, and where a project "
                   "keeps what it knows.",
        "body": [
            "The third lecture builds the layer that turns a chat assistant into a working tool. "
            "We start with skills: packaged, reusable instructions that give an agent a defined "
            "competence it can apply repeatedly rather than being re-explained each time. We then "
            "work with APIs directly, calling external services from our own code and understanding "
            "what the agent can and cannot reach on its own. From there we cover MCP, what the "
            "protocol is for, what it actually does, and why a standard interface between models "
            "and tools matters once more than one tool is involved.",
            "The lecture then widens to the harness around the model: the surrounding tooling that "
            "decides what the model sees, what it is allowed to do, and how its output is captured "
            "and checked. A significant part of the session is devoted to project memory, meaning "
            "where information about a project is kept so that it survives beyond a single "
            "conversation. We distinguish between the different approaches, memory that belongs to "
            "the project and lives in files and repositories under our control, and memory that "
            "belongs to the AI system and is managed for us, and we discuss when each is "
            "appropriate and what each one costs.",
            "In this course a packaged skill takes a concrete form: the BKM, short for Best Known "
            "Method. A BKM is a GitHub repository that teaches one thing from start to finish with "
            "an AI assistant beside the learner. The catalogue is at "
            "[babook.co.il/bkm](https://babook.co.il/bkm/) and currently includes a full-stack "
            "Django site deployed on Render, the ESP32 Single Button kit, the Terasic DE10-Lite "
            "FPGA, Fusion360 3D design, and the restoration of scanned 8mm film. The ESP32 kit BKM "
            "is the one participants use to bring their boards up ahead of the hackathon in "
            "Lecture 5.",
            "Working with a BKM takes four steps. First, install the tools: Git, VS Code, and an AI "
            "assistant inside it, Claude Code or GitHub Copilot. Second, clone the BKM repository "
            "to your computer with git clone. Third, open the folder in VS Code and start the AI "
            "chat. Fourth, ask the assistant what to do now, with a plain question such as \"Hi, "
            "what do I do now?\", and then follow its guidance. The learner does not read the "
            "repository as documentation. The AI reads it, and the repository's own instruction "
            "files, a CLAUDE.md or copilot-instructions.md together with its skills folder, carry "
            "the knowledge the assistant needs to mentor the learner through the material. This is "
            "project memory in its most portable form, and it is the same mechanism the lecture "
            "examines in the rest of the session.",
            "The practice for this lecture is to build a working application on top of free APIs.",
        ],
        "fields": [
            ("Goal", "TBD"),
            ("Topics", "TBD"),
            ("Hands-on", "Building a small application that consumes one or more free public APIs."),
            ("Deliverable", "TBD"),
        ],
    },
    {
        "num": 4,
        "slug": "lesson-04",
        "title": "Formal process, specs and the virtual AI team",
        "kind": "Lecture and practice",
        "tagline": "Specifications, backlogs and agile method applied to a team of agents you "
                   "manage yourself.",
        "body": [
            "The fourth lecture moves from single tasks to real projects. A larger project cannot "
            "be held in one prompt or one conversation, so it needs a formal process around it. We "
            "work with specifications, backlogs and agile practice, and we borrow directly from the "
            "world of software engineering and engineering team process, because these methods were "
            "designed for exactly the problem we now have: coordinating work across several actors "
            "toward a result none of them holds in full.",
            "On top of that process we build a virtual AI team. The participant stops acting as a "
            "single operator and starts acting as the manager of that team: deciding what work "
            "exists, who takes which part, in what order, and what counts as done. The lecture "
            "treats this management side seriously, because it is the skill that determines whether "
            "the process holds together.",
            "The second focus is formal documentation. We use markdown files as the working "
            "substrate of the project, holding the specification, the backlog, the decisions and "
            "the state of the work, so that the process is stable, inspectable and reproducible "
            "rather than living in a chat history. Throughout, the human stays in the loop as the "
            "point where the work is reviewed and approved.",
        ],
        "fields": [
            ("Goal", "TBD"),
            ("Topics", "The formal co-coding process: interview, spec, data model gate, the virtual "
                       "team of roles, backlog and sprints, test-first execution, review at every "
                       "sprint end. See the explanation, tutorial and skill under Materials."),
            ("Hands-on", "TBD"),
            ("Deliverable", "TBD"),
        ],
        "materials": [
            ("Explanation: the formal process", "lesson-04-formal-process.html"),
            ("Tutorial: the process on a small project", "lesson-04-tutorial.html"),
            ("Skill: formal-process for Claude Code and Copilot", "lesson-04-skill.html"),
            ("Video: The Art of co-coding #1 (Avi Salmon)", "https://youtu.be/iMrC16J-LaQ"),
            ("Video: Avi teaches Tal, session 1 (Hebrew)", "https://youtu.be/sCUKI1ceQR8"),
            ("FullStackBKM repository", "https://github.com/avisalmon/FullStackBKM"),
        ],
    },
    {
        "num": 5,
        "slug": "lesson-05",
        "title": "ESP32 hackathon",
        "kind": "Competition",
        "tagline": "Two hours, unseen tasks, hardware nobody was taught. Graded on speed.",
        "body": [
            "The fifth session is a hackathon on hardware. Each participant receives an ESP32 kit "
            "in advance, with no tutorial, no guided instructions and no prepared example to copy. "
            "Bringing the board up is their own problem, and whatever they know about it by the day "
            "of the session they learned through AI rather than from a course on embedded systems.",
            "The format is a timed competition among the participants. Tasks are handed out at the "
            "start of the session and are not published in advance, so nobody can prepare a "
            "solution beforehand. Each participant works for two hours and completes as many tasks "
            "as they can. Grading is based on the time taken to complete each task, which makes "
            "speed the measured quantity rather than elegance.",
            "The purpose is to put the claim of the course under real conditions. The participants "
            "hold only shallow knowledge of the technology, acquired on their own in a short time, "
            "and are asked to produce working results under time pressure on problems they have not "
            "seen. What the session demonstrates is how much a practical engineer can actually "
            "deliver at that speed using agentic AI tools, and where the limits of the approach "
            "show up.",
            "The subject being taught is transferable and is not specific to the ESP32. What "
            "matters is the method: how to interrogate an unfamiliar domain through AI, how to tell "
            "a confident wrong answer from a correct one before you know the field well enough to "
            "see it, and how to converge on working hardware without a tutorial.",
        ],
        "fields": [
            ("Preparation", "The ESP32 kit is distributed ahead of the session. Participants bring "
                            "the board up on their own, without tutorials, before they arrive."),
            ("Format", "Two hours, individual competition, tasks revealed at the start."),
            ("Grading", "Based on time to complete each task."),
            ("Deliverable", "Working solutions to as many of the assigned tasks as possible, "
                            "demonstrated on the participant's own hardware."),
        ],
    },
    {
        "num": 6,
        "slug": "lesson-06",
        "title": "AI theory 1: classical AI, from statistics to the eve of the transformer",
        "kind": "Theory",
        "tagline": "The vocabulary and methods that came before large language models, and when "
                   "they remain the right choice.",
        "body": [
            "The sixth lecture is the first of four sessions on AI in depth. It covers artificial "
            "intelligence as it existed before large language models: statistical methods and "
            "classical machine learning, and the line of technologies that led up to, but does not "
            "include, the transformer era.",
            "The emphasis is on terminology and on the methods themselves. Participants should come "
            "out able to read the vocabulary of the field and know what the standard techniques do: "
            "supervised and unsupervised learning, regression and classification, clustering, "
            "feature engineering, evaluation and the reasons models fail on data they have not "
            "seen. This matters partly because the current generation of systems is built on these "
            "foundations and its own vocabulary is inherited from them.",
            "The lecture also makes a practical argument. Not every problem needs a large language "
            "model. Many tasks are solved better, faster, more cheaply and far more predictably by "
            "a classical method, and an engineer who reaches for the largest available model every "
            "time is choosing a cannon for work that calls for a smaller instrument. We look at "
            "cases where the classical approach is the correct engineering choice, and at how to "
            "tell which situation you are in.",
        ],
        "fields": [
            ("Goal", "participants read the vocabulary of machine learning fluently (supervised, "
                     "unsupervised, classification, regression, clustering, reinforcement "
                     "learning, labeling, training, inference, model, parameters, features) and "
                     "can decide, for a given engineering problem, whether a classical model or a "
                     "large language model is the correct choice."),
            ("Topics", "a short history from mechanical computers to the point where the human "
                       "stops writing the program and the machine learns it, through Turing's "
                       "question and Samuel's 1959 definition; the three families of learning: "
                       "supervised (classification and regression), unsupervised (clustering) and "
                       "reinforcement learning, with game playing as the example; the stages of "
                       "getting a model: labeling, learning, inference; features and feature "
                       "engineering; the named classical methods at the level of intuition: linear "
                       "and logistic regression, decision trees, k-nearest neighbours, k-means; "
                       "gradient descent as the search for parameters; evaluation: train/test "
                       "split, accuracy, precision and recall, the confusion matrix; why models "
                       "fail on unseen data: overfitting, data leakage and distribution shift, "
                       "with the husky versus wolf example; artificial neural networks: the "
                       "biological analogy, the history from 1965 to 2015, how weights are tuned "
                       "on training examples, a working PyTorch network for handwritten digits, "
                       "and what image recognition and early generative models could do; the "
                       "practical argument: when a classical model beats a large language model on "
                       "cost, latency, determinism, data volume and explainability. Transformers "
                       "and large language models are out of scope here and belong to Lecture 7."),
            ("Hands-on", "using scikit-learn on a small tabular dataset (for example the Titanic "
                         "passenger list), participants train a classifier, evaluate it on "
                         "held-out data, deliberately overfit it and observe the failure, then "
                         "solve the same prediction task by prompting a large language model, and "
                         "compare the two on accuracy, cost, latency and repeatability."),
            ("Deliverable", "a notebook containing both approaches and a short written comparison "
                            "stating which approach the participant would choose for this problem "
                            "and why."),
        ],
        "materials": [
            ("Lecture slides", "lesson-06-slides.html"),
            ("PyTorch MNIST example", "lesson-06-mnist.py"),
        ],
    },
    {
        "num": 7,
        "slug": "lesson-07",
        "title": "AI theory 2: large language models and transformers",
        "kind": "Theory and practice",
        "tagline": "The architecture and the mathematics, then train a small transformer of your "
                   "own on TinyStories.",
        "body": [
            "The seventh lecture is the second of the four in-depth sessions and picks up where "
            "lesson 6 stopped. It follows the development of large language models and the "
            "transformer architecture that made them possible, and covers both the ideas and the "
            "mathematics underneath them: tokenization and embeddings, attention and why it "
            "replaced what came before, the structure of a transformer block, and what training "
            "and inference actually consist of.",
            "The reason for teaching the mathematics is practical rather than academic. Much of "
            "what appears mysterious about working with these systems follows directly from how "
            "they operate. Context limits, the cost of long inputs, sensitivity to how a prompt is "
            "phrased, the difference between what a model knows and what it has been given to read, "
            "and the reasons a confident answer can still be wrong, all become predictable once the "
            "mechanism is understood. Participants who know what happens behind the scene design "
            "better agentic flows: they structure context deliberately, decide what to put in front "
            "of the model and what to keep out, and stop expecting behaviour the architecture "
            "cannot provide.",
            "The session carries a task. Each participant trains a small transformer of their own "
            "on the TinyStories dataset, a corpus of short, simple stories designed so that a model "
            "small enough to train on ordinary hardware can still produce coherent language. The "
            "point is not to build something competitive. It is to run the full loop once, from "
            "data to tokenizer to training to generation, and to see the mechanism from the inside "
            "rather than described on a slide.",
        ],
        "fields": [
            ("Goal", "Participants can explain, step by step, how a transformer turns "
                      "a sequence of tokens into a probability for the next token: "
                      "embeddings and position, queries, keys and values, scaled dot-"
                      "product attention with a causal mask, multiple heads, the feed-"
                      "forward network and the residual stream, and the output scores; "
                      "they can read the attention formula and the code of a "
                      "transformer block; and they can derive from the mechanism the "
                      "practical rules for working with these models: why long context "
                      "is expensive, why facts belong in the context rather than in the "
                      "model's memory, and why a fluent answer can still be wrong."),
            ("Topics", "Language modelling as next-token prediction; why counting "
                        "n-grams and recurrent networks ran into limits, and what the "
                        "2017 transformer changed; tokens and token ids; embeddings as "
                        "learned vectors and meaning as geometry; the dot product as a "
                        "measure of similarity; position embeddings; attention as a "
                        "lookup with queries, keys and values; the attention formula "
                        "worked through with real numbers, including the scaling by the "
                        "square root of the dimension and the causal mask; attention "
                        "patterns and multiple heads in a real trained model; the feed-"
                        "forward network, layer normalisation and the residual stream; "
                        "stacking blocks and counting parameters; from the last vector "
                        "to logits and probabilities; generation as a loop; training: "
                        "free labels, cross-entropy, a real training run from random "
                        "text to coherent stories; pre-training, instruction tuning and "
                        "preference training; scale from a classroom model to GPT-3 and "
                        "the scaling laws; consequences for engineering work: the "
                        "quadratic cost of context and the KV cache, knowledge in the "
                        "weights versus knowledge in the context, confident errors "
                        "outside the training distribution, attention as a limited "
                        "budget and the sensitivity of the output to phrasing."),
            ("Hands-on", "Train a small transformer on the TinyStories dataset, taking it from raw "
                         "data through tokenization and training to generated text."),
            ("Deliverable", "A trained model, the code that produced it, and a sample of its "
                            "output."),
        ],
        "materials": [
            ("Lecture slides: follow one sentence through the machine", "lesson-07-slides.html"),
            ("TinyStories training script", "lesson-07-tinygpt.py"),
        ],
    },
    {
        "num": 8,
        "slug": "lesson-08",
        "title": "Inside the harness: how an IDE hosts an agent",
        "kind": "Theory and practice",
        "tagline": "Take apart the building blocks of Visual Studio Code, then build a working "
                   "harness of your own.",
        "body": [
            "The eighth lecture is the third of the four in-depth sessions, and it opens the tool "
            "that participants have been using since the start of the course. Visual Studio Code is "
            "built from a small number of clearly separated parts: the editor core, the extension "
            "host that runs third party code out of process, the language server protocol, the "
            "debug adapter protocol, the terminal, and the extension API that binds them together. "
            "We go through these parts and see what each one is responsible for.",
            "The reason for the detour is that an AI harness is built out of exactly these pieces. "
            "The harness is what stands between a model and the work: it decides what the model is "
            "shown, which tools it may call, how a call is executed, what comes back, and what the "
            "user is asked to approve. Once the structure of the editor is clear, the structure of "
            "the agent running inside it stops being mysterious, and the behaviour of any agentic "
            "tool becomes something that can be reasoned about rather than guessed at.",
            "Participants then build a harness of their own. It is small and it does not need to "
            "compete with anything, but it must genuinely work: take a request, assemble context, "
            "call a model, execute a tool, return the result, and keep the human in control of what "
            "is allowed to happen. Building one is the fastest way to understand every harness the "
            "participant will use afterwards.",
        ],
        "fields": [
            ("Goal", "TBD"),
            ("Topics", "TBD"),
            ("Hands-on", "Build a working AI harness: context assembly, a model call, tool "
                         "execution, and a human approval step."),
            ("Deliverable", "A running harness, with its source, that completes at least one task "
                            "end to end."),
        ],
        "materials": [
            ("Lecture slides: Under the hood, from tokens to the harness", "lesson-08-slides.html"),
        ],
    },
    {
        "num": 9,
        "slug": "lesson-09",
        "title": "The 10X engineer on the exponential slope",
        "kind": "Lecture",
        "tagline": "Working in a field where the tools, the methods and the profession change "
                   "faster than they can be learned.",
        "body": [
            "The ninth lecture is the last of the four in-depth sessions, and it steps back from "
            "the tools to the position of the engineer who uses them. The technology is changing on "
            "an exponential slope: capabilities that justified a job title arrive as a product "
            "feature within a year, methods taught at the start of a semester are dated by the end "
            "of it, and the useful life of a specific skill is now shorter than the time it takes "
            "to acquire it properly.",
            "The lecture examines what that means for a working engineer. It covers what remains "
            "stable when the tools do not: judgment, the ability to specify a problem, "
            "responsibility for a result, and the capacity to learn a new domain quickly, which is "
            "the ability the ESP32 session was designed to exercise. It covers what it costs to "
            "stay current, how to distinguish a genuine shift from noise, and why the ability to "
            "discard a hard-won method without regret is now part of the job.",
            "The cultural side is treated as seriously as the technical one. The expectations "
            "placed on engineers, the way teams are organized, what counts as competent work and "
            "who is credited with it are all moving, and an engineer who tracks only the technology "
            "will be surprised by the rest. The session closes the theory block by putting the "
            "course itself in that context: what it teaches will age, and the point is to leave "
            "with a way of working rather than with a set of current answers.",
        ],
        "fields": [
            ("Goal", "TBD"),
            ("Topics", "TBD"),
            ("Hands-on", "TBD"),
            ("Deliverable", "TBD"),
        ],
    },
    {
        "num": 10,
        "slug": "lesson-10",
        "title": "Physical AI",
        "kind": "Theory",
        "tagline": "AI that perceives and acts in the world, and the research being done on it at "
                   "the Technion.",
        "body": [
            "The tenth lecture closes the theoretical part of the course and turns to "
            "physical AI: systems that perceive and act in the physical world rather than only "
            "producing text. This is the direction the field is moving in now, and it is the point "
            "where the course's own hardware work connects to current research.",
            "The lecture covers the terminology and the problems that define the area. Perception "
            "from real sensors, control under uncertainty, the gap between a model trained in "
            "simulation and the same model running on a real device, latency and safety constraints "
            "that do not exist when the output is text, and what it means for a learned policy to "
            "act on the world with consequences that cannot be undone.",
            "The second half presents research being carried out at the Technion in this area, so "
            "that participants see the work as it is actually being done, by whom, and on what "
            "problems, rather than as a survey of the literature.",
        ],
        "fields": [
            ("Goal", "TBD"),
            ("Topics", "TBD"),
            ("Hands-on", "TBD"),
            ("Deliverable", "TBD"),
        ],
    },
    {
        "num": 11,
        "slug": "lesson-11",
        "title": "Personal project, definition and start of work",
        "kind": "Working session",
        "tagline": "Each participant defines a project in their own field and begins building it.",
        "body": [
            "The eleventh session is a working week devoted to the personal project that each "
            "participant will develop and later present. Each participant chooses a subject from "
            "their own professional field and defines a project built at level two, using the tools "
            "and methodologies taught in the course. It can be a simulator, an analysis tool, a "
            "tutorial or teaching tool, or anything else that genuinely belongs to their profession.",
            "The session is spent on definition first: stating what the project is, what it is for, "
            "what it will produce, and how it will be judged as finished. Once the definition "
            "holds, participants begin building. The work continues outside class, and the session "
            "exists to make sure every project starts from a specification rather than from an "
            "impulse.",
            "The point of ownership is worth stating plainly here. The project may be built "
            "entirely by AI, and that is acceptable. What is not delegated is responsibility: the "
            "participant owns the result, answers for it, and must be able to explain, defend and "
            "correct every part of it. That distinction is the subject of the course, and the "
            "project is where it is tested.",
        ],
        "fields": [
            ("Goal", "TBD"),
            ("Topics", "TBD"),
            ("Hands-on", "Defining the personal project and beginning implementation."),
            ("Deliverable", "A written project definition, and the beginning of a working "
                            "implementation under version control."),
        ],
    },
    {
        "num": 12,
        "slug": "lesson-12",
        "title": "Project presentations",
        "kind": "Presentations",
        "tagline": "Each participant presents and demonstrates their project to the class. Sessions "
                   "12 and 13.",
        "body": [
            "The final two sessions are given to presentations. Each participant presents the "
            "personal project defined in lesson 11 and demonstrates it live to the rest of the "
            "class. The presentation covers what the project does, how it was built, which of the "
            "course methods were used and where they helped or failed, and what the participant "
            "would do differently.",
            "The demonstration is required. A project that cannot be shown running is not finished. "
            "Participants should also expect questions about their own code from the room and from "
            "the staff, since being able to explain and defend the work is part of what is being "
            "assessed.",
        ],
        "fields": [
            ("Format", "Live presentation and working demonstration to the class."),
            ("Deliverable", "The completed project, its repository, and the presentation given in "
                            "class."),
        ],
        "label": "Sessions 12 and 13",
    },
]


def e(text):
    return html.escape(text, quote=False)


LINK_RE = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]+)\)")


def prose(text):
    """Escape a paragraph, rendering markdown links [label](url) as anchors."""
    out = []
    pos = 0
    for m in LINK_RE.finditer(text):
        out.append(e(text[pos:m.start()]))
        out.append(
            f'<a href="{html.escape(m.group(2))}" target="_blank" rel="noopener">'
            f"{e(m.group(1))}</a>"
        )
        pos = m.end()
    out.append(e(text[pos:]))
    return "".join(out)


def field_value(value):
    if value == "TBD":
        return '<span class="tbd">TBD</span>'
    return e(value)


def page(title, body, depth):
    up = "../" if depth else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<link rel="stylesheet" href="{up}assets/style.css">
</head>
<body>
{body}
</body>
</html>
"""


def site_nav(current, depth):
    up = "../" if depth else ""
    home_cls = ' class="active"' if current == "home" else ""
    det_cls = ' class="active"' if current == "details" else ""
    items = [
        f'<a href="{up}index.html"{home_cls}>Course home</a>',
        f'<a href="{up}course-details.html"{det_cls} data-plain="1">Course details</a>',
    ]
    for L in LESSONS:
        label = L.get("label", f"Lesson {L['num']}")
        cls = ' class="active"' if current == L["slug"] else ""
        items.append(
            f'<a href="{up}lessons/{L["slug"]}.html"{cls}>'
            f'<span class="n">{e(label)}</span>'
            f'<span class="t">{e(L["title"])}</span></a>'
        )
    return '<nav class="sidenav">\n' + "\n".join(items) + "\n</nav>"


def masthead(kicker, title, subtitle, meta_items, home_link=False, up_prefix=None, credit=None):
    up = ("../" if home_link else "") if up_prefix is None else up_prefix
    back = f'<a class="back" href="{up}index.html">Back to course home</a>' if home_link else ""
    metas = "".join(f"<span>{e(m)}</span>" for m in meta_items)
    kick = f'<p class="kicker">{e(kicker)}</p>' if kicker else ""
    sub = f'<p class="sub">{e(subtitle)}</p>' if subtitle else ""
    cred = f'<p class="credit">{e(credit)}</p>' if credit else ""
    return f"""<header class="masthead">
  <div class="wrap">
    {back}
    {kick}
    <h1>{e(title)}</h1>
    {sub}
    {cred}
    <div class="meta">{metas}</div>
  </div>
</header>"""


def build_index():
    lede = INTRO[0]

    rows = []
    for L in LESSONS:
        label = L.get("label", f"Lesson {L['num']}")
        flag = '<span class="row-video">Recording</span>' if L.get("video") else ""
        rows.append(f"""      <a class="lesson-row" href="lessons/{L['slug']}.html">
        <span class="row-num">{e(label)}</span>
        <span class="row-main">
          <span class="row-title">{e(L['title'])}{flag}</span>
          <span class="row-tag">{e(L['tagline'])}</span>
        </span>
        <span class="row-kind">{e(L['kind'])}</span>
      </a>""")
    lesson_rows = "\n".join(rows)

    body = f"""{masthead(
        COURSE["institution"] + ", academic year " + COURSE["year"],
        COURSE["title"],
        COURSE["subtitle"],
        [COURSE["status"], "Last updated " + COURSE["updated"]],
        credit=COURSE["instructors"],
    )}

<div class="layout">
{site_nav("home", 0)}
<main>

  <section id="about">
    <p class="opening">{e(lede)}</p>
    <p class="more-link"><a href="course-details.html">Full course details, requirements and grading</a></p>
    <div class="downloads">
      <span class="dl-label">Printable one page flyer</span>
      <a class="dl" href="downloads/10x-engineer-flyer-he.pdf">Hebrew, PDF</a>
      <a class="dl" href="downloads/10x-engineer-flyer-en.pdf">English, PDF</a>
    </div>
  </section>

  <section id="lessons">
    <h2>Lessons</h2>
    <div class="lesson-list">
{lesson_rows}
    </div>
  </section>

</main>
</div>

<footer>{e(COURSE['title'])}, {e(COURSE['institution'])}, academic year {e(COURSE['year'])}. Draft under construction.</footer>
"""
    with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as f:
        f.write(page(COURSE["title"] + ": course syllabus", body, depth=0))


def build_details():
    intro = "\n    ".join(f"<p>{e(p)}</p>" for p in INTRO)

    facts = "\n".join(
        f"<tr><td>{e(k)}</td><td>{field_value(v)}</td></tr>" for k, v in FACTS
    )
    grades = "\n".join(
        f"<tr><td>{e(k)}</td><td>{e(v)}</td></tr>" for k, v in GRADING
    )
    staff = "\n".join(
        f'<tr><td>{e(r)}</td><td>{e(n)}</td><td class="tbd">TBD</td>'
        f'<td class="tbd">TBD</td></tr>'
        for r, n in (("Lecturer", "Avi Salmon, Intel Israel"),
                     ("Lecturer", "Yuval Vered, Intel Israel"))
    )

    sched = []
    for L in LESSONS:
        label = L.get("label", str(L["num"]))
        week = label.replace("Lesson ", "").replace("Sessions ", "")
        sched.append(
            f'<tr><td>{e(week)}</td>'
            f'<td><a href="lessons/{L["slug"]}.html">{e(L["title"])}</a></td>'
            f'<td>{e(L["kind"])}</td>'
            f'<td class="tbd">TBD</td></tr>'
        )
    schedule = "\n".join(sched)

    body = f"""{masthead(
        "Course details",
        "AI 10X Engineer",
        "Full syllabus, requirements, schedule and grading",
        [COURSE["institution"], "Academic year " + COURSE["year"],
         COURSE["status"], "Last updated " + COURSE["updated"]],
        home_link=True,
        up_prefix="",
    )}

<div class="layout">
{site_nav("details", 0)}
<main>

  <section id="overview">
    <h2>Course overview</h2>
    {intro}
    <div class="downloads">
      <span class="dl-label">Printable one page flyer</span>
      <a class="dl" href="downloads/10x-engineer-flyer-he.pdf">Hebrew, PDF</a>
      <a class="dl" href="downloads/10x-engineer-flyer-en.pdf">English, PDF</a>
    </div>
  </section>

  <section id="facts">
    <h2>Course details</h2>
    <table>
      <thead><tr><th>Field</th><th>Value</th></tr></thead>
      <tbody>
{facts}
      </tbody>
    </table>
  </section>

  <section id="staff">
    <h2>Instructor and staff</h2>
    <table>
      <thead><tr><th>Role</th><th>Name</th><th>Contact</th><th>Office hours</th></tr></thead>
      <tbody>
{staff}
      </tbody>
    </table>
  </section>

  <section id="objectives">
    <h2>Learning objectives</h2>
    <p class="tbd">TBD</p>
  </section>

  <section id="requirements">
    <h2>Prerequisites and what participants need</h2>
    <p>Required: <span class="tbd">TBD</span></p>
    <p>Recommended: <span class="tbd">TBD</span></p>
    <p>{e(REQUIREMENTS)}</p>
  </section>

  <section id="schedule">
    <h2>Schedule</h2>
    <table>
      <thead><tr><th>Week</th><th>Topic</th><th>Kind</th><th>Date</th></tr></thead>
      <tbody>
{schedule}
      </tbody>
    </table>
  </section>

  <section id="grading">
    <h2>Grading</h2>
    <table>
      <thead><tr><th>Component</th><th>Weight</th></tr></thead>
      <tbody>
{grades}
        <tr class="total"><td>Total</td><td>100%</td></tr>
      </tbody>
    </table>
  </section>

  <section id="policies">
    <h2>Policies</h2>
    <p class="tbd">TBD. Attendance, AI usage policy, collaboration, late submissions, academic integrity.</p>
  </section>

  <section id="resources">
    <h2>Resources</h2>
    <p class="tbd">TBD</p>
  </section>

</main>
</div>

<footer>{e(COURSE['title'])}, {e(COURSE['institution'])}, academic year {e(COURSE['year'])}. Draft under construction.</footer>
"""
    with open(os.path.join(ROOT, "course-details.html"), "w", encoding="utf-8") as f:
        f.write(page("Course details: AI 10X Engineer", body, depth=0))


def build_lesson(i, L):
    label = L.get("label", f"Lesson {L['num']}")
    body_html = "\n    ".join(f"<p>{prose(p)}</p>" for p in L["body"])
    fields = "\n".join(
        f"      <dt>{e(k)}</dt><dd>{field_value(v)}</dd>" for k, v in L["fields"]
    )
    materials = L.get("materials")
    if materials:
        items = "\n".join(
            f'      <li><a href="{e(href)}">{e(label)}</a></li>' for label, href in materials
        )
        materials_html = f"    <ul class=\"materials\">\n{items}\n    </ul>"
    else:
        materials_html = '    <p class="tbd">TBD</p>'

    slides = [(label, href) for label, href in (materials or []) if href.endswith("-slides.html")]
    if slides:
        s_label, s_href = slides[0]
        s_name = s_label.split(": ", 1)[1] if ": " in s_label else L["title"]
        presentation = f"""  <section id="presentation">
    <h2>Presentation</h2>
    <a class="deck-card" href="{e(s_href)}">
      <span class="deck-kicker">Lecture slides</span>
      <span class="deck-title">{e(s_name[0].upper() + s_name[1:])}</span>
      <span class="deck-open">Open the presentation</span>
    </a>
    <p class="deck-note">Runs in the browser, nothing to install. Press N inside the presentation for the speaker notes.</p>
  </section>

"""
    else:
        presentation = ""

    prev_link = ""
    next_link = ""
    if i > 0:
        p = LESSONS[i - 1]
        prev_link = f'<a class="prev" href="{p["slug"]}.html">Previous: {e(p["title"])}</a>'
    if i < len(LESSONS) - 1:
        n = LESSONS[i + 1]
        next_link = f'<a class="next" href="{n["slug"]}.html">Next: {e(n["title"])}</a>'

    video_id = L.get("video")
    if video_id:
        recording = f"""    <div class="video-frame">
      <iframe src="https://www.youtube-nocookie.com/embed/{e(video_id)}"
              title="{e(L['title'])}, lesson recording"
              loading="lazy"
              allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
              referrerpolicy="strict-origin-when-cross-origin"
              allowfullscreen></iframe>
    </div>
    <p class="video-note"><a href="https://youtu.be/{e(video_id)}" target="_blank" rel="noopener">Open the recording on YouTube</a></p>"""
    else:
        recording = """    <div class="video-placeholder" role="img" aria-label="Recording not yet available">
      <div class="vp-inner">
        <div class="vp-mark"></div>
        <p class="vp-title">Recording not yet available</p>
        <p class="vp-note">The video for this lesson will be published here after the session is recorded.</p>
      </div>
    </div>"""

    body = f"""{masthead(label, L["title"], L["tagline"], [L["kind"]], home_link=True)}

<div class="layout">
{site_nav(L["slug"], 1)}
<main>

{presentation}  <section id="recording">
    <h2>Lesson recording</h2>
{recording}
  </section>

  <section id="description">
    <h2>Description</h2>
    {body_html}
  </section>

  <section id="at-a-glance">
    <h2>At a glance</h2>
    <dl class="fields">
{fields}
    </dl>
  </section>

  <section id="materials">
    <h2>Materials</h2>
{materials_html}
  </section>

  <nav class="pager">
    {prev_link}
    {next_link}
  </nav>

</main>
</div>

<footer>{e(COURSE['title'])}, {e(COURSE['institution'])}, academic year {e(COURSE['year'])}. Draft under construction.</footer>
"""
    out = os.path.join(LESSON_DIR, L["slug"] + ".html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(page(f"{label}: {L['title']}", body, depth=1))


def main():
    os.makedirs(LESSON_DIR, exist_ok=True)
    build_index()
    build_details()
    for i, L in enumerate(LESSONS):
        build_lesson(i, L)
    print(f"built index.html, course-details.html and {len(LESSONS)} lesson pages")


if __name__ == "__main__":
    main()
