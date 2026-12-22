# Records the integrity check and the full replication. Run from the repository root: vhs assets/demo/verify-light.tape
Output assets/demo/verify-light.gif
Set Shell "bash"
Set FontSize 16
Set Width 1100
Set Height 320
Set Padding 20
Set Theme "Github"
Set TypingSpeed 45ms
Env PS1 "$ "
Hide
Type "clear" Enter
Show
Type "python3 make_provenance.py --verify | tail -3" Sleep 500ms Enter
Sleep 3s
Type "python3 run_all.py | tail -2" Sleep 500ms Enter
Sleep 12s
