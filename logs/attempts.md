# Run log notes

## Earlier livestreamed run (proof clip on stream)

- Timer started only after typing `deepseek` and pressing **OK**.
- Full natural play: ch0 kill dialogue → game exits → immediate relaunch → black → END → hanging CG.
- The livestream captured the hanging CG before 16s, but the timer was left running because my frame-polling script crashed right after relaunch and never issued `/stop`.
- All four `.chr` files were deleted by `ch0_kill`.

## Official clean run — 11.96s (this repo, frame verified)

- Timer was reset to `0.00 READY` and left idle during untimed setup (name typed: `deepseek`).
- Pressed **OK** (Return confirms the name prompt), then started the timer immediately.
- Held Ctrl to fast-forward the ch0 kill dialogue; the game deleted all `.chr` files and exited at **3.503s**.
- Relaunched the game immediately at **3.554s**.
- Boot splash detected missing `sayori.chr` and ran `s_kill_early`: black at **6.38s**, END at **11.505s**, hanging CG visible during fade at timer **11.30s** in the GIF, fully visible with END text gone at **11.96s** (official time). Script detection lagged.
- Script stopped the timer late at **13.290s**: `{"elapsed": 13.289511708000646, "running": false, "stopped": true}`.
- Character files left: `0`. Game left running on the hanging CG screen.
