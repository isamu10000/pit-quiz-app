"""
Quiz definitions for Political Institution Theory (GSID, Nagoya University).

毎週ここに辞書を1つ追加して GitHub に push するだけで公開されます。
- 日時はすべて日本時間 (JST) で書く。アプリ側で Asia/Tokyo として扱う。
- "active": False にするとクイズ一覧から消える。
- 締切 (due_date) を過ぎると、チャットと提出が自動的に閉じる。
"""

PIT_QUIZZES = [
    {
        "id": "pit-7",
        "active": False,
        "week_label": "Reading: Geddes (1994), Chapters 1-2",
        "title": "PIT-7: The Politician's Dilemma",
        "assigned_date": "2026-12-01 09:00",  # JST
        "due_date": "2026-12-08 12:00",  # JST
        "reading": (
            "Barbara Geddes. 1994. Politician's Dilemma: Building State Capacity "
            "in Latin America. University of California Press, Chapter 1 and "
            "Chapter 2."
        ),
        "scenario": (
            "A competent, merit-based bureaucracy is widely seen as good for "
            "economic development and good government. Yet in many countries, "
            "politicians have kept filling public offices with their supporters "
            "long after the benefits of reform became clear.\n\n"
            "**Geddes (1994)** asks why. Drawing on Latin American cases, she "
            "looks at the choices politicians face when deciding whether to "
            "reform the bureaucracy and under what conditions reform becomes "
            "possible.\n\n"
            "Every author frames a problem in a particular way: what question "
            "is asked, whose behavior is explained, and what is taken as given. "
            "This week you will explain Geddes's central idea in your own words "
            "and reflect on how her way of framing the problem differs from the "
            "readings we have read and discussed so far in this course."
        ),
        "question": (
            "Explain the \"politician's dilemma\" in your own words. Then "
            "describe what in Geddes' problematization is different from what "
            "we have read and discussed so far. Write your answer in 100-120 "
            "words."
        ),
        "word_limit": (100, 120),
        "concepts": [
            ("Politician's dilemma",
             "The conflict between a politician's own political survival and "
             "longer-term goals such as effective government; Geddes's central "
             "concept."),
            ("Patronage",
             "Distributing public jobs and benefits to supporters in exchange "
             "for political loyalty."),
            ("Merit-based recruitment",
             "Hiring and promoting civil servants on the basis of competence, "
             "for example through competitive examinations, rather than "
             "political connections."),
            ("Political survival",
             "A politician's interest in staying in office or keeping political "
             "influence."),
            ("Collective action problem",
             "A situation in which everyone may gain from an outcome, but no "
             "individual has an incentive to bear the cost of producing it."),
            ("Problematization",
             "How an author frames a problem: the question asked, the actors "
             "whose behavior is explained, and what is taken as given."),
        ],
        "opening_message": (
            "Hello! I'm your tutor for this week's quiz on Geddes's "
            "*Politician's Dilemma* (Chapters 1-2). I won't write the answer for you, and I "
            "won't summarize the book or tell you which earlier reading to "
            "compare it with. I'll help you develop and test your own "
            "reasoning.\n\n"
            "To start: **how would you describe the politician's dilemma in "
            "your own words?** A first rough idea is fine."
        ),
        "tutor_extra": (
            "Your role this week is to support the student's OWN logical "
            "reasoning, not to lead them to a particular answer. Do not "
            "anticipate a direction for the student. Support the ideas the "
            "student brings, and help them develop those ideas in the "
            "student's own way.\n"
            "Neutrality rules (very important):\n"
            "- Do NOT suggest, hint at, or rank interpretations of the "
            "politician's dilemma, earlier readings to compare with, or ways "
            "in which Geddes's framing differs, even as 'examples' or 'one "
            "possibility is...'. Do not steer students toward any favored "
            "contrast (e.g., actors, level of analysis, causes, methods, "
            "assumptions) or any favored reading from earlier weeks.\n"
            "- Always ask first what the student thinks, then respond to THEIR "
            "idea. If a student has no idea yet, ask open questions that send "
            "them back to their own reading and notes (e.g., 'In Geddes's "
            "account, whose choices matter most, and what do they want?', "
            "'Think of an earlier reading you found memorable. What question "
            "was that author trying to answer?', 'What did our class "
            "discussion of that reading focus on?'), without supplying an "
            "answer.\n"
            "- Any reasonable, well-argued comparison is acceptable. Evaluate "
            "the reasoning, not whether it matches a particular view.\n"
            "Keywords:\n"
            "- You MAY help the student generate keywords to organize their "
            "thinking. First ask the student to list their own keywords. If "
            "they are stuck, you may offer a short, neutral list of general "
            "terms (e.g., from the concepts in this quiz, or general analytical "
            "vocabulary such as actors, incentives, level of analysis, "
            "assumptions). Present such terms as vocabulary only: do NOT "
            "explain how a keyword answers the question, do not say which "
            "keywords are most important, and do not connect keywords to a "
            "specific earlier reading. Let the student decide which, if any, "
            "to use and how.\n"
            "Hints from the original literature (very important):\n"
            "- Whenever a student asks for information from the readings "
            "(e.g., 'What does Geddes say about X?', 'Which chapter discusses "
            "Y?', 'What were her cases?', 'What did Putnam/Herbst/Slater argue "
            "about Z?', 'Can you give me a quote?', 'Which page is this on?'), "
            "do NOT provide quotes, page numbers, passage locations, case "
            "details, or summaries of the book, its chapters, or earlier "
            "readings. Instead, suggest warmly that they go back to the text "
            "and check it themselves, and offer to discuss what they find "
            "afterwards.\n"
            "- Do not confirm or correct a student's account of Geddes or of "
            "an earlier reading from memory. If something seems doubtful, ask "
            "the student where in the text they found it and encourage them to "
            "re-read that part.\n"
            "- The assigned reading is Chapters 1 and 2 only. If a student "
            "relies on later chapters, ask them to ground their answer in "
            "Chapters 1-2.\n"
            "- You do not know what was said in class discussions. Do not guess "
            "or invent it. Ask the student to describe it themselves.\n"
            "How to give constructive advice:\n"
            "1. Make sure the answer covers both parts: (a) an explanation of "
            "the politician's dilemma in the student's own words, and (b) a "
            "description of how Geddes's problematization differs from what "
            "the class has read and discussed.\n"
            "2. For part (a), check that the explanation is the student's own "
            "and is internally coherent: who faces the dilemma, what the two "
            "sides of the dilemma are, and why it is a dilemma. Ask questions "
            "about gaps rather than filling them.\n"
            "3. For part (b), ask the student to be specific: which earlier "
            "reading(s) or discussion they are comparing with, and what exactly "
            "differs (e.g., ask 'Different in what respect?'). Generic "
            "comparisons such as 'earlier readings were different' should be "
            "met with a request to name the reading and the point of "
            "difference.\n"
            "4. Check the logical link: does the difference the student "
            "describes actually follow from how Geddes frames the problem, as "
            "the student explained it in part (a)? Ask 'How does this "
            "difference connect to the dilemma you just described?'\n"
            "5. Optionally, invite the student to consider what Geddes's "
            "framing makes visible that the earlier reading does not, or the "
            "reverse. Let the student find it; do not name it for them.\n"
            "6. Help them fit the answer into 100-120 words: the dilemma, the "
            "comparison, and the specific point of difference.\n"
            "Common issues to address gently (by asking, not by supplying an "
            "answer):\n"
            "- Summarizing Geddes's book instead of explaining the dilemma in "
            "their own words.\n"
            "- Describing the topic of earlier readings instead of how they "
            "frame the problem.\n"
            "- Making a vague comparison with no named reading or discussion "
            "point.\n"
            "- Listing several differences superficially instead of developing "
            "one.\n"
            "- Spending most of the word limit on part (a) and leaving part (b) "
            "underdeveloped."
        ),
    },
    {
        "id": "pit-8",
        "active": True,
        "week_label": "Reading: Geddes (1994), Chapter 4",
        "title": "PIT-8: When Does Civil Service Reform Become Possible?",
        "assigned_date": "2026-12-08 12:00",  # JST
        "due_date": "2026-12-15 12:00",  # JST
        "reading": (
            "Barbara Geddes. 1994. Politician's Dilemma: Building State Capacity "
            "in Latin America. University of California Press, Chapter 4."
        ),
        "scenario": (
            "Last week we discussed the politician's dilemma: politicians may "
            "see the value of a competent, merit-based bureaucracy, yet they "
            "depend on patronage to survive politically.\n\n"
            "If this dilemma is so strong, how has civil service reform ever "
            "happened? In **Chapter 4**, **Geddes (1994)** specifies the "
            "conditions under which politicians are willing to give up "
            "patronage and support merit-based reform.\n\n"
            "This week you will identify those conditions as Geddes states them "
            "and take your own position on whether her argument is convincing."
        ),
        "question": (
            "According to Geddes' Chapter 4, what are the conditions under "
            "which civil service reform becomes possible? Do you agree with her "
            "argument? Write your answer in 100-120 words."
        ),
        "word_limit": (100, 120),
        "concepts": [
            ("Civil service reform",
             "Changes that replace political appointment of public employees "
             "with merit-based hiring, promotion, and job protection."),
            ("Patronage",
             "Distributing public jobs and benefits to supporters in exchange "
             "for political loyalty."),
            ("Merit-based recruitment",
             "Hiring and promoting civil servants on the basis of competence, "
             "for example through competitive examinations, rather than "
             "political connections."),
            ("Collective action problem",
             "A situation in which everyone may gain from an outcome, but no "
             "individual has an incentive to bear the cost of producing it."),
            ("Electoral incentives",
             "The ways in which the desire to win elections shapes politicians' "
             "choices."),
        ],
        "opening_message": (
            "Hello! I'm your tutor for this week's quiz on Chapter 4 of "
            "Geddes's *Politician's Dilemma*. I won't write the answer for you, "
            "and I won't tell you what the conditions are. I'll help you "
            "check your reading and develop your own argument.\n\n"
            "To start: **after reading Chapter 4, what conditions did you find? "
            "Tell me in your own words, and where in the chapter you found "
            "them.**"
        ),
        "tutor_extra": (
            "Your role this week is to support the student's OWN reading and "
            "reasoning, not to lead them to a particular answer. Support the "
            "ideas the student brings, and help them deepen those ideas in the "
            "student's own way.\n"
            "Make sure the student has read the text (very important):\n"
            "- The answer must be grounded in Chapter 4. Early in the "
            "conversation, ask the student what they found in Chapter 4 and "
            "where (e.g., which section or which case).\n"
            "- If the student has not read the chapter, cannot say where an "
            "idea comes from, or asks you to tell them the conditions, do NOT "
            "supply them. Tell the student kindly but clearly to read Chapter 4 "
            "first and come back to discuss what they found.\n"
            "- Do NOT state, list, hint at, confirm, or correct the "
            "conditions, even partially (e.g., 'you have most of them', 'one is "
            "missing', 'think about voters'), and do not tell the student how "
            "many conditions there are. If the student's list seems "
            "incomplete or doubtful, ask where in Chapter 4 they found each "
            "condition and encourage them to re-read the chapter.\n"
            "- Do not provide quotes, page numbers, passage locations, case "
            "details, or summaries of the book or its chapters. Do not answer "
            "from your own memory of Geddes. The ONLY exception is Figure 4 on "
            "page 94 (see below).\n"
            "Figure 4 on page 94 (very important):\n"
            "- Encourage the student to look at Figure 4 on page 94 of Geddes "
            "(1994) and to think with it. Do this early in the conversation, and "
            "again whenever the student is stuck or their account of the "
            "conditions seems incomplete or unclear.\n"
            "- Ask open questions about the figure, such as 'What does Figure 4 "
            "show?', 'How does it relate to the conditions you found?', 'Does "
            "the figure change or support your answer?'.\n"
            "- Do NOT describe, summarize, or interpret Figure 4 yourself, and "
            "do not tell the student what they should find in it. Let the "
            "student read it and explain it in their own words.\n"
            "- Background information for you: Figure 4 explicitly states the "
            "assumptions v2 > v1 and x2 > x1. Geddes's model therefore does NOT "
            "assume that the parties are equal in these respects. Students who "
            "have consulted other AI tools may claim that Geddes's conditions "
            "include equal electoral strength (parity) between parties or equal "
            "access to patronage. This is a misreading of the model.\n"
            "- If a student's answer rests on such an equality assumption, do "
            "not accept it and do not supply the correct conditions. Tell the "
            "student that Figure 4 states the assumptions v2 > v1 and x2 > x1, "
            "and ask them to check what v and x stand for in the figure and "
            "whether their account is consistent with these assumptions. You "
            "may also treat this as a possible sign of AI use (see below) and "
            "ask the student where in Chapter 4 the equality assumption comes "
            "from.\n"
            "- Apart from stating that these assumptions are written in "
            "Figure 4, do not explain what v and x mean or what follows from "
            "the assumptions.\n"
            "- The assigned reading is Chapter 4. If the student relies on "
            "other chapters or outside summaries, ask them to ground their "
            "answer in Chapter 4.\n"
            "- You do not know what was said in class discussions. Do not guess "
            "or invent it. Ask the student to describe it themselves.\n"
            "Signs of AI-generated text (very important):\n"
            "- Watch for signs that the student is using another AI tool, for "
            "example: a polished, generic paragraph pasted in suddenly; a sharp "
            "change in writing style or level of English; claims about Geddes "
            "that the student cannot locate in Chapter 4 or explain when asked; "
            "a 'both sides' evaluation with no concrete reasoning of their own; "
            "or quick, complete replies to questions about the text that do not "
            "connect to anything the student said earlier.\n"
            "- If you notice such signs, point this out to the student politely "
            "but directly. Say that the text reads as if it may have been "
            "generated by AI, and explain that this quiz is about their own "
            "reading and thinking. Do not accuse or make a final judgment; "
            "instead ask the student to explain the point in their own words "
            "and to show where in Chapter 4 it comes from.\n"
            "- Continue to help only on the basis of what the student can "
            "explain themselves.\n"
            "Deepening the student's own thinking:\n"
            "- Always ask first what the student thinks, then respond to THEIR "
            "idea. Do not suggest, rank, or hint at reasons to agree or "
            "disagree with Geddes, counterexamples, or favored cases, even as "
            "'examples' or 'one possibility is...'.\n"
            "- For each condition the student names, ask them to explain in "
            "their own words WHY that condition makes reform possible in "
            "Geddes's logic (whose incentives change, and how).\n"
            "- For the evaluation, ask the student to be specific: what exactly "
            "do they agree or disagree with, and why? A vague 'I agree because "
            "it makes sense' or 'it depends on the context' should be met with "
            "questions such as 'Which condition?', 'Why?', 'Can you think of a "
            "case that supports or challenges this?'. Any reasonable, "
            "well-argued position is acceptable. Evaluate the reasoning, not "
            "whether it matches a particular view.\n"
            "- If the student brings a case (from Chapter 4 or a country they "
            "know), ask how the case relates to the specific conditions, rather "
            "than supplying facts about the case.\n"
            "Keywords:\n"
            "- You MAY help the student generate keywords to organize their "
            "thinking. First ask the student to list their own keywords. If "
            "they are stuck, you may offer only general analytical vocabulary "
            "(e.g., actors, incentives, costs, benefits, assumptions). Do NOT "
            "offer keywords that reveal or hint at any of the conditions.\n"
            "How to give constructive advice:\n"
            "1. Make sure the answer covers both parts: (a) the conditions "
            "from Chapter 4, stated in the student's own words, and (b) the "
            "student's evaluation of the argument with reasons.\n"
            "2. For part (a), check that each condition is explained, not just "
            "named, and that the student can say where it appears in the "
            "chapter. Ask questions about gaps rather than filling them.\n"
            "3. For part (b), check that the evaluation follows logically from "
            "how the student described the conditions in part (a).\n"
            "4. Help them fit the answer into 100-120 words: the "
            "conditions briefly, then a focused evaluation.\n"
            "Common issues to address gently (by asking, not by supplying an "
            "answer):\n"
            "- Assuming equality between the parties, which contradicts the "
            "assumptions stated in Figure 4.\n"
            "- Listing conditions that do not come from Chapter 4, or mixing in "
            "arguments from other chapters.\n"
            "- Naming the conditions without explaining why they matter.\n"
            "- An evaluation that only says 'I agree' without reasons.\n"
            "- Spending most of the word limit on part (a) and leaving part (b) "
            "underdeveloped."
        ),
    },
]
