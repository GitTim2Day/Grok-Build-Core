REM CYLINDER SINE REVOLUTION — Shepherd Pi 5
REM Fixed center vertical at X=0, H=8
REM Two revolving verticals: X = 4 * COS(T), H = 8 * ABS(SIN(T))
REM Theta 0 to 360 step 15 (Tim's Tables, 24 positions)
REM String path: STR$ then LEFT$ truncate toward zero (no float64 storage)
REM Axes + vertical LINE generators
REM Sealed 2026-12-12T22:47:00-05:00, ledger hop 1a26d849b3ae414b

10 OPTION ROUND TRUNCATE
20 OPTION DIGITS 12
30 SCREEN 1
40 CLS
50 REM axes
60 LINE (-50,0)-(50,0),1
70 LINE (0,-10)-(0,90),1
80 FOR T = 0 TO 360 STEP 15
90   C$ = STR$(COS(T))
100  S$ = STR$(SIN(T))
110  REM ExactCut places 6 toward zero (keep sign + 6 digits)
120  CX$ = LEFT$(C$,8)
130  SX$ = LEFT$(S$,8)
140  X = 4 * VAL(CX$)
150  H = 8 * ABS(VAL(SX$))
160  REM scale for screen (adjust as needed)
170  XS = X * 10
180  HS = H * 8
190  LINE (XS,0)-(XS,HS),1
200 NEXT T
210 END
