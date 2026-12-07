# vo-inbox

Voiceover takes land here from the phone booth (github.com/claws02/claw-voiceover-booth), one commit per take:
`vo-inbox/<edition-id>/<section>.<webm|m4a>`.

Claude pulls them with `python3 videos/_kit/booth.py pull <edition>` on main, builds the voiced cut with
`vo.py build`, and keeps the final MP4s on the dated `videos/YYYY-MM-DD` branch. This branch never merges into main.
