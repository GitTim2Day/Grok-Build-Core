10 REM SCOMA + Circular Voice Seat Dispatcher
20 REM BW BASIC version. English spine. 12 o'clock if-then-else.
30 REM String-first. Fail-closed. Must run on Pi 5 with bwbasic.
40 REM Test harness + circular loop simulation included.
50 DIM T$(20), EXP$(20), ACT$(20), SIM$(10)
60 N = 8
70 T$(1) = "hey shepherd" : EXP$(1) = "wake"
80 T$(2) = "pause" : EXP$(2) = "pause"
90 T$(3) = "good night" : EXP$(3) = "close"
100 T$(4) = "hello world" : EXP$(4) = "process"
110 T$(5) = "" : EXP$(5) = "process"
120 T$(6) = "HEY SHEPHERD" : EXP$(6) = "wake"
130 T$(7) = "stop" : EXP$(7) = "close"
140 T$(8) = "wait" : EXP$(8) = "pause"
150 PRINT "=== Dispatcher Error Test ==="
160 ALLPASS = 1
170 FOR I = 1 TO N
180   GOSUB 1000
190   IF ACT$ <> EXP$(I) THEN ALLPASS = 0
200   PRINT I; ": '"; T$(I); "' -> "; ACT$; " (expected "; EXP$(I); ")"
210 NEXT I
220 PRINT "Dispatcher all_pass: "; ALLPASS
230 REM Keep-alive tests
240 PRINT
250 PRINT "=== SCOMA Keep-Alive Test ==="
260 KAPASS = 1
270 F$ = "196" : GOSUB 2000 : IF KA <> 1 THEN KAPASS = 0
280 PRINT "196 -> "; KA
290 F$ = "197" : GOSUB 2000 : IF KA <> 0 THEN KAPASS = 0
300 PRINT "197 -> "; KA
310 F$ = "196 " : GOSUB 2000 : IF KA <> 1 THEN KAPASS = 0
320 PRINT "196  -> "; KA
330 F$ = "" : GOSUB 2000 : IF KA <> 0 THEN KAPASS = 0
340 PRINT "empty -> "; KA
350 PRINT "Keep-alive all_pass: "; KAPASS
360 REM Circular loop simulation
370 PRINT
380 PRINT "=== Circular Loop Simulation ==="
390 SIM$(1) = "hey shepherd"
400 SIM$(2) = "what time is it"
410 SIM$(3) = "pause"
420 SIM$(4) = "hello"
430 SIM$(5) = "good night"
440 ACTIVE = 0
450 FOR I = 1 TO 5
460   T$(1) = SIM$(I)
470   GOSUB 1000
480   IF ACT$ = "close" THEN PRINT SIM$(I); " -> close Good night." : GOTO 500
490   IF ACT$ = "pause" THEN PRINT SIM$(I); " -> pause Paused." : ACTIVE = 0 : GOTO 480
500   IF ACT$ = "wake" THEN PRINT SIM$(I); " -> wake I'm listening." : ACTIVE = 1 : GOTO 480
510   IF ACTIVE = 1 AND ACT$ = "process" THEN PRINT SIM$(I); " -> process You said: "; SIM$(I) ELSE PRINT SIM$(I); " -> ignored"
520 NEXT I
530 END
1000 REM Dispatcher subroutine. Input T$(1), output ACT$
1010 ACT$ = "process"
1020 IF T$(1) = "" THEN RETURN
1030 TL$ = T$(1)
1040 IF INSTR(TL$, "hey shepherd") > 0 OR INSTR(TL$, "HEY SHEPHERD") > 0 OR INSTR(TL$, "Hey Shepherd") > 0 THEN ACT$ = "wake" : RETURN
1050 IF INSTR(TL$, "pause") > 0 OR INSTR(TL$, "PAUSE") > 0 OR INSTR(TL$, "hold") > 0 OR INSTR(TL$, "wait") > 0 OR INSTR(TL$, "WAIT") > 0 THEN ACT$ = "pause" : RETURN
1060 IF INSTR(TL$, "good night") > 0 OR INSTR(TL$, "stop") > 0 OR INSTR(TL$, "done") > 0 OR INSTR(TL$, "that's all") > 0 THEN ACT$ = "close" : RETURN
1070 RETURN
2000 REM Keep-alive check. Input F$, output KA (1/0)
2010 KA = 0
2020 IF F$ = "" THEN RETURN
2030 IF RIGHT$(F$, 1) = " " THEN F$ = LEFT$(F$, LEN(F$)-1)
2040 IF F$ = "196" THEN KA = 1
2050 RETURN
