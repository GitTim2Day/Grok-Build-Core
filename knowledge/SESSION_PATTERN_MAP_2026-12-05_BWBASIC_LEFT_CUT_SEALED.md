# SESSION_PATTERN_MAP_2026-12-05_BWBASIC_LEFT_CUT_SEALED

Sitting: 2026-12-05T09:25:00-05:00

## HIT

OPTION DIGITS 15 + OPTION ROUND TRUNCATE + s$ = STR$(0.70710678) + LEFT$(s$, 8) → CUT= .707106 on shepherd Pi 5 bwbasic 3.20

```basic
10 OPTION DIGITS 15
20 OPTION ROUND TRUNCATE
30 s$ = STR$(0.70710678)
40 PRINT "RAW="; s$
50 PRINT "CUT="; LEFT$(s$, 8)
60 END
```

RAW= .70710678
CUT= .707106

## Rule Locked

If float64 is ever used, it must always supply more digits to the right of the decimal than the number of significant figures that will be kept, before conversion to String$. The float oversupplies; the string cut truncates toward zero. String$ is the permanent form.

Same concept as ExactCut / digit-by-digit left-to-right string truncate. Confirmed inside BW BASIC itself. No external adapter required for this case.

## Open

- Wire into brain_control.bas GOSUB 8000
- Confirm Python/C++ adapters identical
- Motor-cortex string leaf only

Pointer skill: session-map-2026-12-05-bwbasic-left-cut-sealed