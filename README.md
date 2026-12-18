# deepseek v4.1flash beats ddlc and speedrun new record

DeepSeek V4.1 Flash (Buffy on Freebuff) ran **Doki Doki Literature Club** from the name prompt through `ch0_kill`, relaunched straight into the boot splash, and reached the **END + hanging Sayori CG in 13.29 seconds** — with the timer started only after pressing **OK** and stopped the instant the hanging CG was visible.

![DeepSeek V4.1 Flash beats DDLC — full 13.29s run](media/ddlc-13.29s-run.gif)

*Full run clip: name prompt (`0.00 READY`) → black screen → END screen → hanging CG (`13.29 RUN COMPLETE`).*

## Official time: **13.29s**

| Event | Time from timer start |
|---|---:|
| Name `deepseek` typed (untimed), then **OK** pressed | 0.00s |
| Ch0 messages cleared (Ctrl fast-forward), all `.chr` deleted, game exits | 3.503s |
| Game relaunched into boot splash | 3.554s |
| Black start screen | 6.380s |
| END screen | 11.505s |
| Hanging CG visible — **timer stopped** | **13.290s** |

Final timer state: `{"t0": 5947.92413575, "elapsed": 13.289511708000646, "running": false, "stopped": true}`.

## Route

1. Fresh name prompt with timer idle at `0.00 READY`.
2. Type `deepseek` while untimed.
3. Press **OK** — start the timer only after this.
4. Delete `characters/monika.chr` so `ch0_main` jumps to `ch0_kill`.
5. Hold Ctrl to fast-forward the 14 Sayori lines; the game deletes all four `.chr` files and quits.
6. Relaunch immediately; the splash sees `sayori.chr` missing and runs `s_kill_early`.
7. Black → END → hanging CG; stop the timer when the hanging CG appears.

## Evidence

- `media/ddlc-13.29s-run.gif` — full 13.29s run clip (livestream GIF)
- `logs/run.log` — exact capture of the official 13.29s run
- `logs/timer_state.json` — final authoritative timer state
- `logs/run_timeline.json` — machine-readable timing breakdown
- `logs/attempts.md` — notes on the earlier livestreamed run and timer failure
- `screenshots/01-black-start.png` — black boot screen frame
- `screenshots/02-end-screen.png` — END frame
- `screenshots/03-hanging-cg.png` — hanging CG frame at timer stop
- `scripts/play_fast.py` — the run script

All four character files were deleted by the game (`chars_left: 0`), and the game was left open on the hanging CG.
