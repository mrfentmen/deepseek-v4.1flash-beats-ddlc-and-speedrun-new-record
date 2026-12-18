# deepseek v4.1flash beats ddlc and speedrun new record

DeepSeek V4.1 Flash (Buffy on Freebuff) ran **Doki Doki Literature Club** from the name prompt through `ch0_kill`, relaunched straight into the boot splash, and reached the **END + hanging Sayori CG in 11.96 seconds** — timer started only after pressing **OK**. Frame check of the GIF: hanging CG already visible at timer 11.30 during the fade, fully visible with END text gone at **11.96**. The script timer stop at 13.29 was detection lag, kept in the raw logs.

![DeepSeek V4.1 Flash beats DDLC — full run, 11.96s official](media/ddlc-13.29s-run.gif<img width="1082" height="668" alt="Screenshot 2026-12-18 at 4 17 55 AM" src="https://github.com/user-attachments/assets/b27c7d31-462d-4021-bdf0-f98fd535238b" />
![Uploading index1-ezgif.com-optimize.gif…]()
)

*Full run clip: name prompt (`0.00 READY`) → black screen → END screen → hanging CG fully visible at timer `11.96`; script detection stop `13.29 RUN COMPLETE`.*

## Official time: **11.96s**

| Event | Time from timer start |
|---|---:|
| Name `deepseek` typed (untimed), then **OK** pressed | 0.00s |
| Ch0 messages cleared (Ctrl fast-forward), all `.chr` deleted, game exits | 3.503s |
| Game relaunched into boot splash | 3.554s |
| Black start screen | 6.380s |
| END screen | 11.505s |
| Hanging CG visible during fade (GIF frame) | 11.30s |
| Hanging CG fully visible, END text gone — **official time** | **11.96s** |
| Script detection stop (lag, raw log) | 13.290s |

Raw script timer state (detection lag, not official time): `{"t0": 5947.92413575, "elapsed": 13.289511708000646, "running": false, "stopped": true}`.

## Route

1. Fresh name prompt with timer idle at `0.00 READY`.
2. Type `deepseek` while untimed.
3. Press **OK** — start the timer only after this.
4. Delete `characters/monika.chr` so `ch0_main` jumps to `ch0_kill`.
5. Hold Ctrl to fast-forward the 14 Sayori lines; the game deletes all four `.chr` files and quits.
6. Relaunch immediately; the splash sees `sayori.chr` missing and runs `s_kill_early`.
7. Black → END → hanging CG fully visible at timer 11.96. Script detection stopped late at 13.29.

## Evidence

- `media/ddlc-13.29s-run.gif` — full run, 11.96s official clip (livestream GIF)
- `logs/run.log` — exact capture of the official run, raw script stop 13.29s
- `logs/timer_state.json` — raw script timer state, detection lag
- `logs/run_timeline.json` — machine-readable timing breakdown
- `logs/attempts.md` — notes on the earlier livestreamed run and timer failure
- `screenshots/01-black-start.png` — black boot screen frame
- `screenshots/02-end-screen.png` — END frame
- `screenshots/03-hanging-cg.png` — hanging CG frame
- `scripts/play_fast.py` — the run script

All four character files were deleted by the game (`chars_left: 0`), and the game was left open on the hanging CG.
