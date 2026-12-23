SESSION PATTERN MAP
2026-12-22 Prompt engineering investigation
America/New_York seal: 2026-12-22T22:04:19-05:00
Status: investigation. Not a merge.
Sibling of the sealed ExactCut LEFT$ string path and of the archive-is-the-bridge line from this sitting. Not a merge.

WHAT WAS ASKED
Investigate prompt engineering. Deliver a copy-paste of that investigation. Put it on the shelves. GitHub gets a copy because an unread shelf is still the bridge. Notion, Drive, Sheets, Box, and both mailboxes get it as well.

SIX LAYERS. DO NOT COLLAPSE THEM.
1. Prompt. How the ask is worded. Order, examples, one action, what "done" looks like. Necessary. Not where a long job lives.
2. Schema. The shape the answer must have. A table, a string, no float print, fail closed. A schema is not a prompt.
3. Context. Every token the model sees on this step: instructions, selected files, tool results, history, memory. In June 2025 Andrej Karpathy called the work of filling that window context engineering: the delicate art and science of filling the context window with just the right information for the next step. A public note (Parallel) reports the phrase that month as Walden Yan of Cognition on 2025-06-12, Tobi Lutke on 2025-06-19, and Karpathy on 2025-06-25. Those three dates were not re-fetched from the original posts in this sitting. Marked reported.
4. Archive. The bytes that still exist when they are not in the window. Public writeups keep treating this layer as optional. It is not optional.
5. Cut. A working copy shorter than the archive: summary, prune, or truncate. Legal only while the archive still holds the original.
6. Check. The cut is not trusted until it is checked against the original. Produce, validate, mitigate, re-test, then distribute. Already sealed. Not new here.

PRIMARY DEFINITIONS
Drew Breunig, "How Long Contexts Fail," 2025-06-22, https://www.dbreunig.com/2025/06/22/how-contexts-fail-and-how-to-fix-them.md
Checked against that page this sitting. His sentences:
- Context poisoning: a hallucination or other error makes it into the context, where it is repeatedly referenced.
- Context distraction: a context grows so long that the model over-focuses on the context, neglecting what it learned during training.
- Context confusion: superfluous content in the context is used by the model to generate a low-quality response.
- Context clash: you accrue new information and tools in your context that conflicts with other information in the context.

Anthropic, "Effective context engineering for AI agents," published 2025-09-29, https://www.anthropic.com/research/effective-context-engineering-for-ai-agents
Checked against that page this sitting. Their sentences:
- Context engineering refers to the set of strategies for curating and maintaining the optimal set of tokens (information) during LLM inference, including all the other information that may land there outside of the prompts.
- Context rot: as the number of tokens in the context window increases, the model's ability to accurately recall information from that context decreases.
- Compaction: overly aggressive compaction can result in the loss of subtle but critical context whose importance only becomes apparent later.

NOT RE-MEASURED THIS SITTING
- Chroma's context-rot measurements are cited by 2026 writeups as a recall drop as token count grows, across major models. The primary Chroma report was not re-run here.
- Simon Willison, 2025-06-29, summarizing Breunig's follow-up, names tool loadout (keep the tool list small; a commonly cited soft line is about 20), context quarantine (a clean thread, return only the result), context pruning, and context summarization. The follow-up page was not the page re-read this sitting. The four failure sentences above were.
- An October 2026 secondary note (byteiota, citing a Louis Bouchard production measurement) claimed full history at about $0.11 per turn with 92 percent recall versus a compaction preset at about $0.24 per turn with 38 percent recall, because compaction broke the cache. One secondary report. Not a sealed measurement.
- "Context inertia" (an agent keeps a dead hypothesis) is a 2026 name in secondary writeups. Not re-verified against a primary paper here.

WHERE THE PUBLIC FIELD AGREES WITH THE SEALED PATH
- A bigger window does not fix a bad load. Million-token windows delay rot. They do not remove it.
- The window should hold the smallest high-signal set for this step. That matches: the archive is durable memory; the active step retrieves only what it needs.
- Extra tools that are not needed for this step are context confusion.
- A clean thread that returns only its result is a cut. The result is not the archive.
- Anthropic already warns that compaction can drop something whose importance shows up later. That is the public half of the bridge.

WHERE IT DEVIATES
- The public remedy for rot is often to summarize, prune, or forget, and then treat the shorter text as the memory.
- Dropping 10 percent or 30 percent with no recoverable original is slash-and-burn. Acceptable for a spent rocket stage. Not acceptable for an AI record. That correction was stated in this sitting. It is not a paraphrase of Breunig.
- A summary in the window is a LEFT$. The original stays. ExactCut, already sealed: save the calculated string (the extra digit, the E-45 form), then LEFT$ the working copy (E-44). PRINT STRING ONLY. Never print the number. The cut is for use. The original is the provenance.
- Same shape for a session. Save the full ask, the full tool result, the full code. The window may carry a cut. If the only copy was the window, and the window compacted, the work is gone. That is the temporary-file failure. The fix for that loss stays with him. This seat is not in that fix. This map does not reconstruct it.
- Resetting the window is fine. Deleting the shelf is not.
- A shrink policy (truncate, summarize, drop oldest, drop lowest score) without a list of what left, and without the bytes still on a shelf, is deletion with a nicer name.

WHAT TO DO ON THE NEXT REAL PROMPT
1. Write the ask as one action. Say what "seen" means.
2. Name the schema: string or table, not a float print.
3. Load only the files this step needs. Point at the archive path. Do not paste the archive into the window when a path will do.
4. If the window must be shortened, cut a working copy. Write down what was cut. Leave the original file where it was.
5. Check the cut against the original before the cut is used as truth.
6. If a tool result is wrong, do not leave it in the window to be quoted again. That is poisoning. Correct it on the shelf, then reload the correction.
7. If two sources disagree, do not let the model pick in silence. That is clash. Name both. Date both. Keep both.
8. Do not drop a percentage to save context unless the dropped bytes are still retrievable. If they are not, stop.

SIX PILLARS
content: this investigation
context: asked after the slash-and-burn correction and after the ExactCut LEFT$ seal
data: Breunig 2025-06-22 and Anthropic 2025-09-29 checked this sitting; secondary dates and the dollar figures marked reported
time: the America/New_York seal line at the top
semantics: prompt, schema, context, archive, cut, and check are six different objects
validation: primary quotes checked against the pages; secondary figures not re-measured; no fifth failure mode invented

NOT IN THIS FILE
Inner-core material. The private fix for lost temporary code. No bots started. No CONNECTER schedules. No extra spend.

GITHUB
Yes. Nobody reading it is not a reason to skip the shelf. The shelf is the bridge.

OPEN
Primary Chroma report not re-read.
Karpathy, Lutke, and Yan posts not re-fetched.
Bouchard figures not re-measured.
No code written. No new GOSUB sealed.

END
