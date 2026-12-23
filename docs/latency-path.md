# Where the time goes on one turn

| Hop | Measured | Do we control it |
|---|---|---|
| Caller stops, speech to text decides they're done | endpointing set to 500 ms; actual wait not measured | yes, the setting |
| Model decides or writes | 0.55 to 2.4 s per turn (call 206e9ce4) | partly: model and prompt length |
| Tool call to Mesa API | about 0.55 s | no |
| Voice produces first audio | not measured on its own | partly: provider |
| Final text to next audio, no tool | median 0.64 s, worst 3.27 s (28 turns, includes tool turns' first words) | |
| Final text to answer, with a tool | median 4.5 s, worst 9.9 s (12 turns) | |

3 real calls: 28936d28, 206e9ce4, a8a27d51.
