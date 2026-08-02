# MYFORTH Glossary

Entries are archival snapshots from MYFORTH.BLK.

## Glossary

### FALSE ( -- n )

10: SYSTEN INDEPENDENT SETUP.

*Source:* block 10, line 3; kind: definition.

### TRUE ( -- n )

10: SYSTEN INDEPENDENT SETUP.

*Source:* block 10, line 3; kind: definition.

### WORDSIZE ( -- n )

Constant used by 10: systen independent setup.

*Source:* block 10, line 6; kind: constant.

### CELLS ( N1 -- N2 )

10: SYSTEN INDEPENDENT SETUP.

*Source:* block 10, line 7; kind: definition.

### CELL+ ( N1 -- N2 )

10: SYSTEN INDEPENDENT SETUP.

*Source:* block 10, line 8; kind: definition.

### CELL- ( N1 -- N2 )

10: SYSTEN INDEPENDENT SETUP.

*Source:* block 10, line 9; kind: definition.

### CHARSIZE ( -- n )

Constant used by 10: systen independent setup.

*Source:* block 10, line 11; kind: constant.

### CHARS ( N1 -- N2 )

10: SYSTEN INDEPENDENT SETUP.

*Source:* block 10, line 12; kind: definition.

### CHAR+ ( N1 -- N2 )

10: SYSTEN INDEPENDENT SETUP.

*Source:* block 10, line 13; kind: definition.

### CHAR- ( N1 -- N2 )

10: SYSTEN INDEPENDENT SETUP.

*Source:* block 10, line 14; kind: definition.

### MAX-N ( -- n )

Constant used by 10: systen independent setup.

*Source:* block 10, line 16; kind: constant.

### DEPTH ( -- N )

SP@ S0 @ SWAP - 1 CELLS /

*Source:* block 11, line 6; kind: commented-out definition.

### THRU ( from to -- )

Common utilities and comments  1/1.

*Source:* block 11, line 13; kind: definition.

### PICK ( N1 -- N2 )

1+ CELLS SP@ + @

*Source:* block 12, line 4; kind: commented-out definition.

### TUCK ( n1 n2 -- n2 n1 n2 )

SWAP OVER

*Source:* block 12, line 10; kind: commented-out definition.

### NIP ( n1 n2 -- n2 )

SWAP DROP

*Source:* block 12, line 11; kind: commented-out definition.

### BOUNDS ( a n -- a+n a )

COMMONLY NEEDED WORDS   1/1.

*Source:* block 12, line 13; kind: definition.

### 1- ( n1 -- n2 )

1 -

*Source:* block 12, line 14; kind: commented-out definition.

### 0<> ( -- )

COMMONLY NEEDED WORDS   1/1.

*Source:* block 12, line 15; kind: definition.

### <> ( n n -- f )

- 0= 0=

*Source:* block 12, line 16; kind: definition, commented-out definition.

### TEMP ( -- addr )

Variable used by misc additiosn  -roll  j  xcreate.

*Source:* block 13, line 4; kind: variable.

### -ROLL ( N1 -- N2 )

Misc additiosn  -ROLL  J  XCREATE.

*Source:* block 13, line 5; kind: definition.

### J ( -- n )

R> R> R> R TEMP ! >R >R >R TEMP @

*Source:* block 13, line 10; kind: commented-out definition.

### XCREATE ( -- )

Misc additiosn  -ROLL  J  XCREATE.

*Source:* block 13, line 13; kind: definition.

### -ROT ( n1 n2 n3 -- n3 n2 n1 )

Misc additiosn  -ROLL  J  XCREATE.

*Source:* block 13, line 15; kind: definition.

### <CMOVE ( A1 A2 N -- )

copies n chars from a1 to a2

*Source:* block 14, line 6; kind: definition.

### (") ( -- )

moves text in definition to PAD

*Source:* block 15, line 4; kind: definition.

### [" ( -- )

get text in definitions, move to pad at exec

*Source:* block 15, line 8; kind: definition.

### (AB") ( -- )

ABORT".

*Source:* block 15, line 11; kind: definition.

### ABORT" ( flag -- )

ABORT".

*Source:* block 15, line 13; kind: definition.

### 2DROP ( x1 x2 -- )

DROP DROP

*Source:* block 16, line 4; kind: commented-out definition.

### 2DUP ( x1 x2 -- x1 x2 x1 x2 )

OVER OVER

*Source:* block 16, line 5; kind: commented-out definition.

### 2OVER ( x1 x2 x3 x4 -- x1 x2 x3 x4 x1 x2 )

3 PICK 3 PICK

*Source:* block 16, line 6; kind: commented-out definition.

### 2SWAP ( d1 d2 -- d2 d1 )

ROT >R ROT R>

*Source:* block 16, line 7; kind: commented-out definition.

### R@ ( -- addr )

Variable used by doubles and return stack   1/1.

*Source:* block 16, line 9; kind: variable.

### EXIT ( -- addr )

Variable used by doubles and return stack   1/1.

*Source:* block 16, line 10; kind: variable.

### 2>R ( n1 n2 -- )

Doubles and return stack   1/1.

*Source:* block 16, line 11; kind: definition.

### 2R> ( -- n1 n2 )

Doubles and return stack   1/1.

*Source:* block 16, line 12; kind: definition.

### 2R@ ( -- n1 n2 )

Doubles and return stack   1/1.

*Source:* block 16, line 13; kind: definition.

### R'@ ( -- N )

2nd Value RTN STK

*Source:* block 16, line 14; kind: definition.

### 2ROT ( d1 d2 d3 -- d2 d3 d1 )

2>R 2SWAP 2R> 2SWAP

*Source:* block 16, line 15; kind: commented-out definition.

### <MATCH> ( ADDR-3, ADDR-2, COUNT-1 -- FLAG )

High level definition of MATCH    1-2.

*Source:* block 17, line 6; kind: definition.

### REFORTH ( -- )

good for input; eg  ." input #" reforth cr ..

*Source:* block 19, line 4; kind: definition.

### BYE ( -- )

good for input; eg  ." input #" reforth cr ..

*Source:* block 19, line 10; kind: definition.

### ASET ( -- addr )

Variable used by good for input; eg  ." input #" reforth cr ..

*Source:* block 19, line 14; kind: variable.

### STRING ( n -- )

STRING AND UTILITES   1/1.

*Source:* block 20, line 4; kind: definition.

### CHAR ( -- n )

STRING AND UTILITES   1/1.

*Source:* block 20, line 5; kind: definition.

### S" ( -- a n )

STRING AND UTILITES   1/1.

*Source:* block 20, line 8; kind: definition.

### C+! ( addr n -- )

increases count by +n

*Source:* block 20, line 9; kind: definition.

### PLACE ( a n a2 -- )

STRING AND UTILITES   1/1.

*Source:* block 20, line 11; kind: definition.

### $C+ ( addr char -- )

STRING AND UTILITES   1/1.

*Source:* block 20, line 13; kind: definition.

### +PLACE ( -- )

a n a2; append count string to a2

*Source:* block 20, line 15; kind: definition.

### VOC. ( a -- voc_id )

Additioanl usefual words.

*Source:* block 21, line 4; kind: definition.

### VOC? ( -- print CURRENT and CONTEXT ID )

Additioanl usefual words.

*Source:* block 21, line 5; kind: definition.

### MORE? ( n -- flag )

n=0 or Q/q pressed flag=false

*Source:* block 21, line 11; kind: definition.

### WORDS ( -- )

show context vocabulary, in columns

*Source:* block 21, line 14; kind: definition.

### TAB ( -- )

utilities:  WORDS.

*Source:* block 22, line 6; kind: definition.

### NOOP ( -- )

utilities:  WORDS.

*Source:* block 22, line 7; kind: commented-out definition.

### @SLOW ( -- addr )

Variable used by utilities:  words.

*Source:* block 22, line 8; kind: variable.

### USTACK ( -- addr )

Variable used by extra stack-    1/2.

*Source:* block 23, line 4; kind: variable.

### PUSH ( n -- )

Extra stack-    1/2.

*Source:* block 23, line 5; kind: definition.

### POP ( -- n )

Extra stack-    1/2.

*Source:* block 23, line 9; kind: definition.

### 2PUSH ( -- d )

Extra stack-    1/2.

*Source:* block 23, line 12; kind: definition.

### 2POP ( -- d )

Extra stack-    1/2.

*Source:* block 23, line 13; kind: definition.

### UCLEAR ( -- )

Extra stack-    1/2.

*Source:* block 23, line 15; kind: definition.

### GET[] ( n1 -- n2 )

USER STACK    2/2.

*Source:* block 24, line 4; kind: definition.

### PUT[] ( n1 n -- )

USER STACK    2/2.

*Source:* block 24, line 5; kind: definition.

### 2GET[] ( n -- d )

USER STACK    2/2.

*Source:* block 24, line 7; kind: definition.

### 2PUT[] ( d n -- )

USER STACK    2/2.

*Source:* block 24, line 10; kind: definition.

### 2U@ ( -- d )

USER STACK    2/2.

*Source:* block 24, line 13; kind: definition.

### U@ ( -- n )

USER STACK    2/2.

*Source:* block 24, line 13; kind: definition.

### 2U'@ ( -- d )

USER STACK    2/2.

*Source:* block 24, line 14; kind: definition.

### U'@ ( -- n )

USER STACK    2/2.

*Source:* block 24, line 14; kind: definition.

### FIGDOS ( -- )

Vocabulary.

*Source:* block 25, line 3; kind: vocabulary.

### R-START ( -- n )

20480 old value: 320K mem

*Source:* block 25, line 4; kind: constant.

### MAXBLK ( -- n )

319 old value for 320K memory

*Source:* block 25, line 6; kind: constant.

### >RAM ( rel-blk# -- offset seg )

MULTI-MEDIA DOS FOR FIGFORTH      1/4   DRJ.

*Source:* block 25, line 8; kind: definition.

### R-CHECK ( n -- n )

MULTI-MEDIA DOS FOR FIGFORTH      1/4   DRJ.

*Source:* block 25, line 11; kind: definition.

### R-RD ( add rel-blk# -- )

MULTI-MEDIA DOS FOR FIGFORTH      1/4   DRJ.

*Source:* block 25, line 13; kind: definition.

### R-WR ( addr rel-blk# -- )

MULTI-MEDIA DOS FOR FIGFORTH      1/4   DRJ.

*Source:* block 25, line 16; kind: definition.

### A: ( -- )

DOS    2/4   DRJ.

*Source:* block 26, line 4; kind: definition.

### HD-DISK ( -- )

DOS    2/4   DRJ.

*Source:* block 26, line 7; kind: definition.

### DD-DISK ( -- )

DOS    2/4   DRJ.

*Source:* block 26, line 8; kind: definition.

### .MEM ( -- )

DOS    2/4   DRJ.

*Source:* block 26, line 10; kind: definition.

### DIR ( -- )

DOS    2/4   DRJ.

*Source:* block 26, line 13; kind: definition.

### RAM: ( -- )

DOS   3/4.

*Source:* block 27, line 3; kind: definition.

### CLEAR-RAM ( -- )

DOS   3/4.

*Source:* block 27, line 5; kind: definition.

### TO-RAM ( -- )

DOS   3/4.

*Source:* block 27, line 8; kind: definition.

### FROM-RAM ( -- )

DOS   3/4.

*Source:* block 27, line 13; kind: definition.

### CASE ( -- )

DR. EAKER'S CASE:     CASE ... OF ... ENDOF ... ENDCASE.

*Source:* block 29, line 3; kind: definition.

### OF ( -- )

XOF

*Source:* block 29, line 7; kind: definition.

### ENDOF ( -- )

DR. EAKER'S CASE:     CASE ... OF ... ENDOF ... ENDCASE.

*Source:* block 29, line 8; kind: definition.

### ENDCASE ( -- )

DR. EAKER'S CASE:     CASE ... OF ... ENDOF ... ENDCASE.

*Source:* block 29, line 10; kind: definition.

### TEST ( -- )

DR. EAKER'S CASE:     CASE ... OF ... ENDOF ... ENDCASE.

*Source:* block 29, line 14; kind: definition.

### CODE-START ( -- )

===== CODE SUPPORT ======.

*Source:* block 30, line 7; kind: definition.

### NEXT ( -- )

===== CODE SUPPORT ======.

*Source:* block 30, line 8; kind: definition.

### XEND-CODE ( -- )

===== CODE SUPPORT ======.

*Source:* block 30, line 9; kind: definition.

### N2BLK ( n -- blk n2 )

VIRTUAL ARRAYS   1/2.

*Source:* block 31, line 4; kind: definition.

### V2MATRIX ( r c strtblk -- )

index starts at 1!!!!

*Source:* block 31, line 6; kind: definition.

### VMATRIX ( r c strtblk -- )

index starts at 1!!!!

*Source:* block 32, line 5; kind: definition.

### DUMP ( addr n -- )

Dump routine    1/1.

*Source:* block 33, line 4; kind: definition.

### PRT-ONLY ( adr -- adr )

User Input words.

*Source:* block 34, line 3; kind: definition.

### $IN ( -- adr )

User Input words.

*Source:* block 34, line 6; kind: definition.

### #IN ( -- n )

User Input words.

*Source:* block 34, line 9; kind: definition.

### MYSELF ( -- )

RECURSION  -- MYSELF.

*Source:* block 35, line 4; kind: definition.

### MYLOOP ( -- )

RECURSION  -- MYSELF.

*Source:* block 35, line 7; kind: definition.

### ODDLOOP ( -- )

RECURSION  -- MYSELF.

*Source:* block 35, line 10; kind: definition.

### FACTORIAL ( -- )

RECURSION  -- MYSELF.

*Source:* block 35, line 16; kind: definition.

### DOQUOTE ( -- )

AFTER (.")

*Source:* block 36, line 3; kind: definition.

### DOLIT ( -- )

AFTER LIT, BRANCHES, AND (LOOP)S

*Source:* block 36, line 7; kind: definition.

### DOWORD ( -- )

MAIN UNTHREADER

*Source:* block 37, line 3; kind: definition.

### UNTHREAD ( -- )

USAGE: UNTHREAD WORD

*Source:* block 38, line 3; kind: definition.

### " ( -- )

UNTHREAD VERSION 2 / SCREEN 3 OF 3.

*Source:* block 38, line 6; kind: definition.

### BLK>PAD ( blk padblk -- )

Copy screens to PAD    1/1.

*Source:* block 39, line 4; kind: definition.

### PAD>BLK ( blk padblk -- )

Copy screens to PAD    1/1.

*Source:* block 39, line 6; kind: definition.

### TO-PAD ( -- )

Copy screens to PAD    1/1.

*Source:* block 39, line 8; kind: definition.

### FROM-PAD ( -- )

Copy screens to PAD    1/1.

*Source:* block 39, line 13; kind: definition.

### EDITOR ( -- )

Vocabulary.

*Source:* block 40, line 3; kind: vocabulary.

### ED_POS ( -- ADR )

Simple Editor Additions 1/3.

*Source:* block 40, line 4; kind: definition.

### SROW ( -- N )

Simple Editor Additions 1/3.

*Source:* block 40, line 5; kind: definition.

### SCOL ( -- N )

Simple Editor Additions 1/3.

*Source:* block 40, line 6; kind: definition.

### GET-STRING ( -- A N )

Simple Editor Additions 1/3.

*Source:* block 40, line 11; kind: definition.

### CC ( -- )

Simple Editor Additions 1/3.

*Source:* block 40, line 12; kind: definition.

### RT ( -- )

Simple Editor Additions 1/3.

*Source:* block 40, line 13; kind: definition.

### LT ( -- )

Simple Editor Additions 1/3.

*Source:* block 40, line 14; kind: definition.

### SET-ADR ( A1 A2 N -- A3 A4 N3 )

Simple editor additions  2/3.

*Source:* block 41, line 4; kind: definition.

### BDELETE ( A1 A2 N -- )

Simple editor additions  2/3.

*Source:* block 41, line 6; kind: definition.

### END_LINE ( -- ADR )

Simple editor additions  2/3.

*Source:* block 41, line 9; kind: definition.

### LINE_INSERT ( N -- )

Simple editor additions  2/3.

*Source:* block 41, line 10; kind: definition.

### LINE_DELETE ( N -- )

Simple editor additions  2/3.

*Source:* block 41, line 11; kind: definition.

### CHECK ( ADR -- )

Simple editor additions  2/3.

*Source:* block 41, line 13; kind: definition.

### >PAD ( -- )

Simple editor additions  2/3.

*Source:* block 41, line 16; kind: definition.

### PAD> ( -- )

Simple editor additions  2/3.

*Source:* block 41, line 17; kind: definition.

### DO_LINE ( -- A1 A2 )

Simple Editor Additions 3/3.

*Source:* block 42, line 3; kind: definition.

### II ( -- )

Simple Editor Additions 3/3.

*Source:* block 42, line 8; kind: definition.

### DEL ( N -- )

Simple Editor Additions 3/3.

*Source:* block 42, line 10; kind: definition.

### DD ( -- )

Simple Editor Additions 3/3.

*Source:* block 42, line 11; kind: definition.

### BK ( -- )

Simple Editor Additions 3/3.

*Source:* block 42, line 12; kind: definition.

### FF ( xxx -- )

Simple Editor Additions 3/3.

*Source:* block 42, line 13; kind: definition.

### WIPE ( -- )

CLEARS CURRENT SCREEN

*Source:* block 43, line 4; kind: help, definition.

### TEXT ( N -- )

GET TEXT USING N AS DELIMITER

*Source:* block 43, line 5; kind: help, definition.

### T ( N -- )

TYPE LINE-N AND UPDATE EDITOR OFFSET

*Source:* block 43, line 6; kind: help, definition.

### H ( N -- )

HOLD LINE-N IN PAD

*Source:* block 43, line 7; kind: help, definition.

### V ( N -- )

PASTE PAD INTO LINE-N

*Source:* block 43, line 8; kind: help.

### L ( -- )

LIST CURRENT SCREEN

*Source:* block 43, line 12; kind: help, definition.

### N ( -- )

NEXT SCREEN

*Source:* block 43, line 13; kind: help, definition.

### B ( -- )

BACK A SCREEN

*Source:* block 43, line 14; kind: help, definition.

### EE ( -- )

SHOW THE CURSOR LINE

*Source:* block 44, line 4; kind: definition, help.

### UP ( -- )

MOVE CUROSR UP A LINE

*Source:* block 44, line 8; kind: definition, help.

### DN ( -- )

MOVE CURSOR DOWN A LINE

*Source:* block 44, line 9; kind: definition, help.

### XX ( -- )

DELETE THE CURRENT LINE

*Source:* block 44, line 10; kind: definition, help.

### SS ( -- )

SPREAD AND INSERT LINE

*Source:* block 44, line 11; kind: definition, help.

### NN ( -- )

FIND NEXT OCCURANCE IN CURRENT SCREEN

*Source:* block 44, line 16; kind: definition, help.

### CHOP ( a n -- a+1, n-1 )

del 1st char

*Source:* block 45, line 4; kind: definition.

### -LEADING ( a1 n1 -- a2 n2 )

Remove leading spaces

*Source:* block 45, line 6; kind: definition.

### NEXT-WORD ( a1 n1 -- a2 n2 a3 n3 )

word & str

*Source:* block 45, line 9; kind: definition.

### PARSE$ ( a1 n1 c -- a2 n2 a3 n3 )

word & str

*Source:* block 45, line 13; kind: definition.

### LEFT$ ( a1 n1 n2 -- a n )

String manipulations.

*Source:* block 46, line 3; kind: definition.

### RIGHT$ ( a1 n1 n2 -- a n )

String manipulations.

*Source:* block 46, line 4; kind: definition.

### MID$ ( a1 n1 n2 n3 -- a n )

String manipulations.

*Source:* block 46, line 5; kind: definition.

### /STRING ( a1 n1 n2 -- a n )

String manipulations.

*Source:* block 46, line 7; kind: definition.

### PARSE ( c -- a n )

String manipulations.

*Source:* block 46, line 8; kind: definition.

### SEARCH-TABLE ( n1 a1 n2 n3 -- nf f )

String manipulations.

*Source:* block 46, line 12; kind: definition.

### /STRING-SPACE ( -- n )

Constant used by 4096 constant /string-space.

*Source:* block 47, line 2; kind: constant.

### NEXT-STRING ( -- addr )

Variable used by 4096 constant /string-space.

*Source:* block 47, line 4; kind: variable.

### $" ( -- a )

4096 CONSTANT /STRING-SPACE.

*Source:* block 47, line 6; kind: definition.

### $COPY ( a1 a2 -- a2 )

4096 CONSTANT /STRING-SPACE.

*Source:* block 47, line 13; kind: definition.

### ASSEMBLER ( -- )

Vocabulary.

*Source:* block 50, line 6; kind: vocabulary.

### RESET ( -- )

mode is a USER V

*Source:* block 50, line 7; kind: definition.

### CLR ( n1 n2 -- n3 )

8086 ASSEMBLER                                     04/28/84.

*Source:* block 50, line 8; kind: definition.

### OR-MODE ( n -- )

8086 ASSEMBLER                                     04/28/84.

*Source:* block 50, line 9; kind: definition.

### AND-MODE ( n -- )

8086 ASSEMBLER                                     04/28/84.

*Source:* block 50, line 10; kind: definition.

### SET-FLAG ( n -- )

8086 ASSEMBLER                                     04/28/84.

*Source:* block 50, line 11; kind: definition.

### CLR-FLAG ( n -- )

8086 ASSEMBLER                                     04/28/84.

*Source:* block 50, line 12; kind: definition.

### IN-RANGE? ( n -- b )

8086 ASSEMBLER                                     04/28/84.

*Source:* block 50, line 14; kind: definition.

### REG? ( -- b )

8086 ASSEMBLER                                     04/28/84.

*Source:* block 50, line 15; kind: definition.

### INDIR-REG? ( n -- n b )

8086 ASSEMBLER                                     04/28/84.

*Source:* block 50, line 16; kind: definition.

### word# ( -- n )

Constant used by 8086 assembler                                     09/24/82.

*Source:* block 51, line 4; kind: constant.

### imm# ( -- n )

Constant used by 8086 assembler                                     09/24/82.

*Source:* block 51, line 5; kind: constant.

### count# ( -- n )

Constant used by 8086 assembler                                     09/24/82.

*Source:* block 51, line 6; kind: constant.

### flag ( COMP: n -- RUN: -- flag )

8086 ASSEMBLER                                     09/24/82.

*Source:* block 51, line 8; kind: definition.

### S-REG ( COMP: n1 -- RUN: -- n2 )

8086 ASSEMBLER                                     09/24/82.

*Source:* block 51, line 15; kind: definition.

### BYTE ( -- )

8086 ASSEMBLER                                     06/07/84.

*Source:* block 52, line 4; kind: definition.

### # ( -- )

8086 ASSEMBLER                                     06/07/84.

*Source:* block 52, line 6; kind: definition.

### #A ( -- n )

8086 ASSEMBLER                                     06/07/84.

*Source:* block 52, line 8; kind: definition.

### reg) ( COMP: n -- RUN: -- n )

8086 ASSEMBLER                                     06/07/84.

*Source:* block 52, line 12; kind: definition.

### W ( -- n )

Constant used by 8086 assembler                                     06/07/84.

*Source:* block 52, line 14; kind: constant.

### S ( -- n )

Constant used by 8086 assembler                                     06/07/84.

*Source:* block 52, line 17; kind: constant, definition.

### (CL) ( -- )

For Shifts & Rots

*Source:* block 53, line 7; kind: definition.

### (DX) ( -- )

CL; For IN, & OUT,

*Source:* block 53, line 8; kind: definition.

### REL ( -- )

For CALL, & JMP,

*Source:* block 53, line 9; kind: definition.

### FAR ( -- )

For CALL, & JMP,

*Source:* block 53, line 10; kind: definition.

### B? ( n1 -- n2 )

8086 ASSEMBLER                                     04/06/84.

*Source:* block 53, line 12; kind: definition.

### V? ( n1 -- n2 )

8086 ASSEMBLER                                     04/06/84.

*Source:* block 53, line 13; kind: definition.

### D? ( n1 -- n2 )

8086 ASSEMBLER                                     04/06/84.

*Source:* block 53, line 14; kind: definition.

### D/? ( n1 -- n2 )

8086 ASSEMBLER                                     04/06/84.

*Source:* block 53, line 15; kind: definition.

### S? ( n1 -- n2 )

8086 ASSEMBLER                                     04/06/84.

*Source:* block 53, line 16; kind: definition.

### DO-REG ( n -- )

8086 ASSEMBLER                                     09/24/83.

*Source:* block 54, line 4; kind: definition.

### DO-MEM ( n -- )

8086 ASSEMBLER                                     09/24/83.

*Source:* block 54, line 6; kind: definition.

### SET-R/M ( n -- )

8086 ASSEMBLER                                     09/24/83.

*Source:* block 54, line 12; kind: definition.

### SET-REG ( n1 n2 -- )

8086 ASSEMBLER                                     09/24/83.

*Source:* block 54, line 14; kind: definition.

### R/M-DIRECT ( S a F or a F D -- a S/D )

8086 ASSEMBLER                                     09/24/82.

*Source:* block 55, line 4; kind: definition.

### R/M-DISPLACE ( S d D or d S D -- d D S or d S D )

8086 ASSEMBLER                                     09/24/82.

*Source:* block 55, line 9; kind: definition.

### R/M-INDIRECT ( S D -- S D or D S )

8086 ASSEMBLER                                     09/24/82.

*Source:* block 55, line 14; kind: definition.

### REG-R/M ( X n -- Y n )

T10

*Source:* block 56, line 4; kind: definition.

### OP-R/M ( X n -- Y )

T9; SET-OP

*Source:* block 56, line 12; kind: definition.

### MODE, ( X n -- )

8086 ASSEMBLER                                     09/24/83.

*Source:* block 57, line 4; kind: definition.

### DATA, ( n -- )

8086 ASSEMBLER                                     09/24/83.

*Source:* block 58, line 4; kind: definition.

### IMM, ( X n -- )

8086 ASSEMBLER                                     09/24/83.

*Source:* block 58, line 9; kind: definition.

### A-IMM, ( n1 0 n2 n3 -- )

8086 ASSEMBLER                                     09/24/83.

*Source:* block 58, line 11; kind: definition.

### B-OFFSET, ( n -- )

8086 ASSEMBLER                                     09/24/83.

*Source:* block 58, line 13; kind: definition.

### W-OFFSET, ( n -- )

8086 ASSEMBLER                                     09/24/83.

*Source:* block 58, line 15; kind: definition.

### OC, ( n -- )

8086 ASSEMBLER                                     09/24/83.

*Source:* block 58, line 17; kind: definition.

### ADDR, ( S D -- )

8086 ASSEMBLER                                     09/24/82.

*Source:* block 59, line 4; kind: definition.

### SEG-R/M ( X n -- Y n )

8086 ASSEMBLER                                     09/24/82.

*Source:* block 59, line 8; kind: definition.

### R-IMM, ( n D -- )

8086 ASSEMBLER                                     09/24/82.

*Source:* block 59, line 15; kind: definition.

### T10 ( -- )

8086 ASSEMBLER                                     10/26/82.

*Source:* block 60, line 3; kind: definition.

### T11 ( -- )

ALL OTHER

*Source:* block 60, line 4; kind: definition.

### T12 ( -- )

AAD, AAM,

*Source:* block 60, line 5; kind: definition.

### T13 ( -- )

8086 ASSEMBLER                                     10/26/82.

*Source:* block 60, line 7; kind: definition.

### T14 ( -- )

8086 ASSEMBLER                                     10/26/82.

*Source:* block 60, line 9; kind: definition.

### T15 ( -- )

8086 ASSEMBLER                                     10/26/82.

*Source:* block 60, line 12; kind: definition.

### T16 ( -- )

8086 ASSEMBLER                                     10/26/82.

*Source:* block 60, line 14; kind: definition.

### T17 ( -- )

8086 ASSEMBLER                                     10/26/82.

*Source:* block 60, line 16; kind: definition.

### T18 ( -- )

8086 ASSEMBLER                                     09/24/83.

*Source:* block 61, line 4; kind: definition.

### T19 ( -- )

8086 ASSEMBLER                                     09/24/83.

*Source:* block 61, line 7; kind: definition.

### T21 ( -- )

8086 ASSEMBLER                                     09/24/83.

*Source:* block 61, line 10; kind: definition.

### T22 ( -- )

8086 ASSEMBLER                                     05/08/84.

*Source:* block 62, line 4; kind: definition.

### T23 ( -- )

8086 ASSEMBLER                                     05/08/84.

*Source:* block 62, line 10; kind: definition.

### T24 ( -- )

8086 ASSEMBLER                                     05/08/84.

*Source:* block 62, line 15; kind: definition.

### T31 ( -- )

8086 ASSEMBLER                                     09/24/82.

*Source:* block 63, line 5; kind: definition.

### T32 ( -- )

8086 ASSEMBLER                                     09/24/83.

*Source:* block 64, line 4; kind: definition.

### T33 ( -- )

AND, OR, XOR,

*Source:* block 64, line 11; kind: definition.

### T34 ( -- )

8086 ASSEMBLER                                     09/24/82.

*Source:* block 65, line 5; kind: definition.

### T41 ( -- )

8086 ASSEMBLER                                     04/21/84.

*Source:* block 66, line 5; kind: definition.

### T42 ( -- )

8086 ASSEMBLER                                     04/21/82.

*Source:* block 67, line 5; kind: definition.

### T43 ( -- )

8086 ASSEMBLER                                     04/21/82.

*Source:* block 67, line 15; kind: definition.

### T51 ( -- )

8086 ASSEMBLER                                     09/24/82.

*Source:* block 68, line 5; kind: definition.

### AAA, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 4; kind: assembler mnemonic.

### CMP, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 4; kind: assembler mnemonic.

### INT, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 4; kind: assembler mnemonic.

### LOOPE, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 4; kind: assembler mnemonic.

### AAD, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 5; kind: assembler mnemonic.

### CMPS, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 5; kind: assembler mnemonic.

### INTO, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 5; kind: assembler mnemonic.

### LOOPNE, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 5; kind: assembler mnemonic.

### AAM, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 6; kind: assembler mnemonic.

### CWD, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 6; kind: assembler mnemonic.

### IRET, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 6; kind: assembler mnemonic.

### LOOPNZ, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 6; kind: assembler mnemonic.

### AAS, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 7; kind: assembler mnemonic.

### DAA, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 7; kind: assembler mnemonic.

### JCXZ, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 7; kind: assembler mnemonic.

### LOOPZ, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 7; kind: assembler mnemonic.

### ADC, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 8; kind: assembler mnemonic.

### DAS, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 8; kind: assembler mnemonic.

### JMP, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 8; kind: assembler mnemonic.

### MOV, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 8; kind: assembler mnemonic.

### ADD, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 9; kind: assembler mnemonic.

### DEC, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 9; kind: assembler mnemonic.

### JC, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 9; kind: assembler mnemonic.

### MOVS, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 9; kind: assembler mnemonic.

### AND, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 10; kind: assembler mnemonic.

### DIV, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 10; kind: assembler mnemonic.

### LAHF, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 10; kind: assembler mnemonic.

### MUL, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 10; kind: assembler mnemonic.

### CALL, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 11; kind: assembler mnemonic.

### ESC, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 11; kind: assembler mnemonic.

### LDS, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 11; kind: assembler mnemonic.

### NEG, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 11; kind: assembler mnemonic.

### CBW, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 12; kind: assembler mnemonic.

### HLT, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 12; kind: assembler mnemonic.

### LEA, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 12; kind: assembler mnemonic.

### NOP, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 12; kind: assembler mnemonic.

### CLC, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 13; kind: assembler mnemonic.

### IDIV, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 13; kind: assembler mnemonic.

### LES, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 13; kind: assembler mnemonic.

### NOT, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 13; kind: assembler mnemonic.

### CLD, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 14; kind: assembler mnemonic.

### IMUL, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 14; kind: assembler mnemonic.

### LOCK, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 14; kind: assembler mnemonic.

### OR, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 14; kind: assembler mnemonic.

### CLI, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 15; kind: assembler mnemonic.

### IN, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 15; kind: assembler mnemonic.

### LODS, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 15; kind: assembler mnemonic.

### OUT, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 15; kind: assembler mnemonic.

### CMC, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 16; kind: assembler mnemonic.

### INC, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 16; kind: assembler mnemonic.

### LOOP, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 16; kind: assembler mnemonic.

### POP, ( -- )

8086 assembler mnemonic.

*Source:* block 69, line 16; kind: assembler mnemonic.

### POPF, ( -- )

8086 assembler mnemonic.

*Source:* block 70, line 4; kind: assembler mnemonic.

### SAHF, ( -- )

8086 assembler mnemonic.

*Source:* block 70, line 4; kind: assembler mnemonic.

### TEST, ( -- )

8086 assembler mnemonic.

*Source:* block 70, line 4; kind: assembler mnemonic.

### PUSH, ( -- )

8086 assembler mnemonic.

*Source:* block 70, line 5; kind: assembler mnemonic.

### SAL, ( -- )

8086 assembler mnemonic.

*Source:* block 70, line 5; kind: assembler mnemonic.

### WAIT, ( -- )

8086 assembler mnemonic.

*Source:* block 70, line 5; kind: assembler mnemonic.

### PUSHF, ( -- )

8086 assembler mnemonic.

*Source:* block 70, line 6; kind: assembler mnemonic.

### SAR, ( -- )

8086 assembler mnemonic.

*Source:* block 70, line 6; kind: assembler mnemonic.

### RCL, ( -- )

8086 assembler mnemonic.

*Source:* block 70, line 7; kind: assembler mnemonic.

### SBB, ( -- )

8086 assembler mnemonic.

*Source:* block 70, line 7; kind: assembler mnemonic.

### XLAT, ( -- )

8086 assembler mnemonic.

*Source:* block 70, line 7; kind: assembler mnemonic.

### RCR, ( -- )

8086 assembler mnemonic.

*Source:* block 70, line 8; kind: assembler mnemonic.

### SCAS, ( -- )

8086 assembler mnemonic.

*Source:* block 70, line 8; kind: assembler mnemonic.

### XOR, ( -- )

8086 assembler mnemonic.

*Source:* block 70, line 8; kind: assembler mnemonic.

### REP, ( -- )

8086 assembler mnemonic.

*Source:* block 70, line 9; kind: assembler mnemonic.

### SEG, ( -- )

8086 assembler mnemonic.

*Source:* block 70, line 9; kind: assembler mnemonic.

### REPE, ( -- )

8086 assembler mnemonic.

*Source:* block 70, line 10; kind: assembler mnemonic.

### SHL, ( -- )

8086 assembler mnemonic.

*Source:* block 70, line 10; kind: assembler mnemonic.

### REPNE, ( -- )

8086 assembler mnemonic.

*Source:* block 70, line 11; kind: assembler mnemonic.

### SHR, ( -- )

8086 assembler mnemonic.

*Source:* block 70, line 11; kind: assembler mnemonic.

### REPNZ, ( -- )

8086 assembler mnemonic.

*Source:* block 70, line 12; kind: assembler mnemonic.

### STC, ( -- )

8086 assembler mnemonic.

*Source:* block 70, line 12; kind: assembler mnemonic.

### REPZ, ( -- )

8086 assembler mnemonic.

*Source:* block 70, line 13; kind: assembler mnemonic.

### STD, ( -- )

8086 assembler mnemonic.

*Source:* block 70, line 13; kind: assembler mnemonic.

### RET, ( -- )

8086 assembler mnemonic.

*Source:* block 70, line 14; kind: assembler mnemonic.

### STI, ( -- )

8086 assembler mnemonic.

*Source:* block 70, line 14; kind: assembler mnemonic.

### ROL, ( -- )

8086 assembler mnemonic.

*Source:* block 70, line 15; kind: assembler mnemonic.

### STOS, ( -- )

8086 assembler mnemonic.

*Source:* block 70, line 15; kind: assembler mnemonic.

### ROR, ( -- )

8086 assembler mnemonic.

*Source:* block 70, line 16; kind: assembler mnemonic.

### SUB, ( -- )

8086 assembler mnemonic.

*Source:* block 70, line 16; kind: assembler mnemonic.

### A-MSG ( -- )

8086 ASSEMBLER                                     09/24/83.

*Source:* block 71, line 3; kind: definition.

### IF, ( n -- a )

8086 ASSEMBLER                                     09/24/83.

*Source:* block 71, line 4; kind: definition.

### ELSE, ( a1 -- a2 )

8086 ASSEMBLER                                     09/24/83.

*Source:* block 71, line 6; kind: definition.

### THEN, ( a -- )

8086 ASSEMBLER                                     09/24/83.

*Source:* block 71, line 8; kind: definition.

### BEGIN, ( -- a )

8086 ASSEMBLER                                     09/24/83.

*Source:* block 71, line 10; kind: definition.

### WHILE, ( n -- a )

8086 ASSEMBLER                                     09/24/83.

*Source:* block 71, line 11; kind: definition.

### REPEAT, ( a a -- )

8086 ASSEMBLER                                     09/24/83.

*Source:* block 71, line 12; kind: definition.

### END, ( a n -- )

8086 ASSEMBLER                                     09/24/83.

*Source:* block 71, line 13; kind: definition.

### @NEXT ( -- n )

Constant used by 8086 assembler                                     09/24/83.

*Source:* block 71, line 15; kind: constant.

### OFFSET16, ( -- )

8086 ASSEMBLER                                     09/24/83.

*Source:* block 71, line 16; kind: definition.

### NEXT, ( -- )

8086 ASSEMBLER                                     09/24/83.

*Source:* block 71, line 17; kind: definition.

### NOT ( -- )

8086 ASSEMBLER    <LOAD THIS AS LAST ASM SCR !>    06/05/84.

*Source:* block 72, line 3; kind: definition.

### = ( -- n )

Constant used by 8086 assembler    <load this as last asm scr !>    06/05/84.

*Source:* block 72, line 4; kind: constant.

### < ( -- n )

Constant used by 8086 assembler    <load this as last asm scr !>    06/05/84.

*Source:* block 72, line 5; kind: constant.

### U> ( -- n )

Constant used by 8086 assembler    <load this as last asm scr !>    06/05/84.

*Source:* block 72, line 6; kind: constant.

### POS ( -- n )

Constant used by 8086 assembler    <load this as last asm scr !>    06/05/84.

*Source:* block 72, line 7; kind: constant.

### CODE ( -- )

8086 ASSEMBLER    <LOAD THIS AS LAST ASM SCR !>    06/05/84.

*Source:* block 72, line 11; kind: definition.

### END-CODE ( -- )

8086 ASSEMBLER    <LOAD THIS AS LAST ASM SCR !>    06/05/84.

*Source:* block 72, line 13; kind: definition.

### ;CODE ( -- )

?CSP COMPILE (

*Source:* block 72, line 14; kind: commented-out definition.

### AX ( -- n )

Constant used by assembler  additions  - not yet incorporated       04/06/84.

*Source:* block 73, line 6; kind: constant.

### SP ( -- n )

Constant used by assembler  additions  - not yet incorporated       04/06/84.

*Source:* block 73, line 7; kind: constant.

### XH ( -- )

ASSEMBLER  ADDITIONS  - not yet incorporated       04/06/84.

*Source:* block 73, line 9; kind: definition.

### XL ( -- )

ASSEMBLER  ADDITIONS  - not yet incorporated       04/06/84.

*Source:* block 73, line 9; kind: definition.

### CRT-I/O ( -- addr )

Variable used by assembler example:  screen control words     drj.

*Source:* block 74, line 3; kind: variable.

### CLEARCRT ( -- )

Assembler example:  screen control words     drj.

*Source:* block 74, line 6; kind: code definition.

### GOTOXY ( x y -- )

Assembler example:  screen control words     drj.

*Source:* block 74, line 9; kind: code definition.

### GETXY ( -- x y )

Assembler example:  screen control words     drj.

*Source:* block 74, line 12; kind: code definition.

### CURSOR ( n -- )

Assembler example:  screen control words     drj.

*Source:* block 74, line 16; kind: code definition.

### CLS ( -- )

4 CURSOR

*Source:* block 74, line 17; kind: definition.

### SEDITOR ( -- )

Vocabulary.

*Source:* block 75, line 3; kind: vocabulary.

### XPAD ( -- adr )

SCREEN EDITOR       DRJ.

*Source:* block 75, line 7; kind: definition.

### BINSERT ( a1 a2 n -- )

insert n positions

*Source:* block 75, line 12; kind: definition.

### ED_OFFSET ( -- addr )

Variable used by screen editor continued       drj.

*Source:* block 76, line 3; kind: variable.

### ROW ( -- n )

SCREEN EDITOR CONTINUED       DRJ.

*Source:* block 76, line 4; kind: definition.

### COL ( -- n )

SCREEN EDITOR CONTINUED       DRJ.

*Source:* block 76, line 5; kind: definition.

### <CXY> ( -- )

SCREEN EDITOR CONTINUED       DRJ.

*Source:* block 76, line 6; kind: definition.

### (T) ( n -- )

SCREEN EDITOR CONTINUED       DRJ.

*Source:* block 76, line 7; kind: definition.

### BORDER ( -- )

SCREEN EDITOR CONTINUED       DRJ.

*Source:* block 76, line 8; kind: definition.

### SHOW ( -- )

T

*Source:* block 76, line 10; kind: definition.

### SCR_ROW ( -- )

T

*Source:* block 76, line 11; kind: definition.

### DOWN ( -- )

SCREEN EDITOR CONTINUED      DRJ.

*Source:* block 77, line 3; kind: definition.

### PUT_CHAR ( n -- )

SCREEN EDITOR CONTINUED      DRJ.

*Source:* block 77, line 7; kind: definition.

### CHAR_INSERT ( n -- )

SCREEN EDITOR CONTINUED      DRJ.

*Source:* block 77, line 8; kind: definition.

### CHAR_DELETE ( n -- )

SCREEN EDITOR CONTINUED      DRJ.

*Source:* block 77, line 9; kind: definition.

### CRETURN ( -- )

SCREEN EDITOR CONTINUED      DRJ.

*Source:* block 77, line 10; kind: definition.

### KILL_LINE ( -- )

make room

*Source:* block 77, line 13; kind: definition.

### ADD_LINE ( -- )

SCREEN EDITOR CONTINUED      DRJ.

*Source:* block 77, line 15; kind: definition.

### LCOPY ( -- )

SCREEN EDITOR CONTINUED      DRJ.

*Source:* block 77, line 17; kind: definition.

### KEYED ( -- )

SCREEN EDITOR CONTINUED       DRJ.

*Source:* block 78, line 3; kind: definition.

### EDIT ( blk -- )

EDITOR        drj.

*Source:* block 79, line 3; kind: definition.

### E ( -- )

EDITOR        drj.

*Source:* block 79, line 6; kind: definition.

### X ( -- )

EDITOR        drj.

*Source:* block 79, line 8; kind: definition.

### P ( -- )

get text and move it to pad

*Source:* block 79, line 9; kind: definition.

### U ( -- )

EDITOR        drj.

*Source:* block 79, line 11; kind: definition.

### LIST ( n -- )

EDITOR        drj.

*Source:* block 79, line 12; kind: definition.

### ED ( -- )

EDITOR        drj.

*Source:* block 79, line 16; kind: definition.

### MATCH ( A1 N1 A2 N2 -- FLAG OFFSET )

MATCH   HELP AND EXAMPLE    1/1.

*Source:* block 85, line 4; kind: definition, help.

### A$ ( -- addr )

MATCH   HELP AND EXAMPLE    1/1.

*Source:* block 85, line 7; kind: string.

### B$ ( -- addr )

MATCH   HELP AND EXAMPLE    1/1.

*Source:* block 85, line 8; kind: string.

### FPMATH ( -- )

Vocabulary.

*Source:* block 90, line 3; kind: vocabulary.

### F#BYTES ( -- n )

Size of floating point number

*Source:* block 90, line 5; kind: constant.

### FSP0 ( -- n )

Point to base of stack.

*Source:* block 90, line 13; kind: constant.

### FDEPTH ( -- n )

F#BYTES  FPSTAT  FPSTAT  FPS0  FDEPTH.

*Source:* block 90, line 16; kind: definition.

### FCLEAR ( -- )

XBIAS  FCLEAR  FDROP                         21:37 23Oct88RS.

*Source:* block 91, line 6; kind: definition.

### FDROP ( r -- )

XBIAS  FCLEAR  FDROP                         21:37 23Oct88RS.

*Source:* block 91, line 11; kind: definition, code definition.

### D0< ( d -- f )

XBIAS  FCLEAR  FDROP                         21:37 23Oct88RS.

*Source:* block 91, line 13; kind: definition.

### FDUP ( r -- r r )

FDUP  FOVER  FSWAP.

*Source:* block 92, line 5; kind: definition, code definition.

### FOVER ( F: r1 r2 -- r1 r2 r1 )

FDUP  FOVER  FSWAP.

*Source:* block 92, line 9; kind: definition.

### FSWAP ( F: r1 r2 -- r2 r1 )

FDUP  FOVER  FSWAP.

*Source:* block 92, line 13; kind: definition.

### FNIP ( F: r1 r2 -- r2 )

FNEGATE  FNIP  FROT  F-ROT.

*Source:* block 93, line 5; kind: definition.

### FROT ( F: r1 r2 r3 -- r2 r3 r1 )

FNEGATE  FNIP  FROT  F-ROT.

*Source:* block 93, line 8; kind: definition.

### F-ROT ( F: r1 r2 r3 -- r3 r1 r2 )

FNEGATE  FNIP  FROT  F-ROT.

*Source:* block 93, line 12; kind: definition.

### FPOP ( r -- | -- d )

FPOP  FPUSH  FPCOPY  F0=.

*Source:* block 94, line 5; kind: definition, code definition.

### FPUSH ( -- r | d -- )

FPOP  FPUSH  FPCOPY  F0=.

*Source:* block 94, line 10; kind: definition, code definition.

### FPCOPY ( r -- r | -- d )

FPOP  FPUSH  FPCOPY  F0=.

*Source:* block 94, line 15; kind: definition, code definition.

### F@ ( -- )

floating point aliases.

*Source:* block 95, line 4; kind: definition.

### F! ( -- )

floating point aliases.

*Source:* block 95, line 5; kind: definition.

### FCONSTANT ( -- )

floating point aliases.

*Source:* block 95, line 7; kind: definition.

### FVARIABLE ( -- )

floating point aliases.

*Source:* block 95, line 8; kind: definition.

### FLOATS ( n -- #FPcells )

floating point aliases.

*Source:* block 95, line 9; kind: definition.

### FP-POPS ( r1 r2 -- | -- d1 d2 )

floating point aliases.

*Source:* block 95, line 11; kind: code definition.

### FPSET ( fp -- fp-frac |d| sign )

f-frac

*Source:* block 96, line 4; kind: code definition.

### FNORM ( fp -- fp )

Floating-point primitives - FNORM                  07/19/82.

*Source:* block 97, line 4; kind: code definition.

### (F*) ( fp1 fp2 -- fp-prod )

Floating-point primitives - F*                     07/19/82.

*Source:* block 98, line 4; kind: code definition.

### F* ( fp1 fp2 -- fp3 )

F*

*Source:* block 99, line 9; kind: definition.

### (F/) ( fp1 fp2 -- fp-quo )

Floating-point primitives - F/                     07/19/82.

*Source:* block 100, line 4; kind: code definition.

### F/ ( f1 f2 -- f3 )

F/

*Source:* block 101, line 12; kind: definition.

### (F+) ( fp1 fp2 -- fp-sum )

Floating-point primitives - F+                     07/25/82.

*Source:* block 102, line 4; kind: code definition.

### F+ ( fp1 fp2 -- fp-sum )

F+

*Source:* block 104, line 4; kind: definition.

### F>D ( fp -- d )

Floating-point conversions                11/26/84 07/17/82.

*Source:* block 105, line 4; kind: definition.

### ?FP" ( flag -- )

Floating-point conversions                11/26/84 07/17/82.

*Source:* block 105, line 6; kind: definition.

### D>F ( d -- fp )

Floating-point conversions                11/26/84 07/17/82.

*Source:* block 105, line 8; kind: definition.

### S>F ( n -- fp )

Floating-point conversions                11/26/84 07/17/82.

*Source:* block 105, line 13; kind: definition.

### S>D ( n -- d )

Floating-point conversions                11/26/84 07/17/82.

*Source:* block 105, line 14; kind: definition.

### F>S ( fp -- d )

Floating-point conversions                11/26/84 07/17/82.

*Source:* block 105, line 15; kind: definition.

### FNEGATE ( fp -- -fp )

Floating-point arithmetic operators       11/25/84 08/03/82.

*Source:* block 107, line 4; kind: definition.

### FABS ( fp -- |fp| )

Floating-point arithmetic operators       11/25/84 08/03/82.

*Source:* block 107, line 5; kind: definition.

### F0= ( fp -- flag )

Floating-point arithmetic operators       11/25/84 08/03/82.

*Source:* block 107, line 7; kind: definition.

### F0< ( fp -- flag )

Floating-point arithmetic operators       11/25/84 08/03/82.

*Source:* block 107, line 9; kind: definition.

### F0> ( fp -- flag )

Floating-point arithmetic operators       11/25/84 08/03/82.

*Source:* block 107, line 10; kind: definition.

### F- ( fp1 fp2 -- fp-diff )

Floating-point arithmetic operators       11/25/84 08/03/82.

*Source:* block 107, line 12; kind: definition.

### F= ( fp1 fp2 -- flag )

Floating-point arithmetic operators       11/25/84 08/03/82.

*Source:* block 107, line 14; kind: definition.

### F< ( fp1 fp2 -- flag )

Floating-point arithmetic operators       11/25/84 08/03/82.

*Source:* block 107, line 16; kind: definition.

### F> ( fp1 fp2 -- flag )

Floating-point arithmetic operators       11/25/84 08/03/82.

*Source:* block 107, line 17; kind: definition.

### FRACTION ( fp -- fp-frac )

Flaoting-point input                      11/26/84 08/03/82.

*Source:* block 108, line 4; kind: definition.

### FWHOLE ( fP -- fp-int )

Flaoting-point input                      11/26/84 08/03/82.

*Source:* block 108, line 6; kind: definition.

### FMOD ( fp1 fp2 -- fp-mod )

Flaoting-point input                      11/26/84 08/03/82.

*Source:* block 108, line 7; kind: definition.

### FTRUNC ( -- )

Flaoting-point input                      11/26/84 08/03/82.

*Source:* block 108, line 10; kind: definition.

### FLOOR ( -- )

Flaoting-point input                      11/26/84 08/03/82.

*Source:* block 108, line 11; kind: definition.

### FROUND ( -- )

Flaoting-point input                      11/26/84 08/03/82.

*Source:* block 108, line 12; kind: definition.

### M> ( -- )

floating point input  FCONVERT.

*Source:* block 109, line 4; kind: definition.

### M< ( -- )

floating point input  FCONVERT.

*Source:* block 109, line 5; kind: definition.

### E. ( f -- )

floating point input  FCONVERT.

*Source:* block 109, line 6; kind: definition.

### F. ( -- )

floating point input  FCONVERT.

*Source:* block 109, line 14; kind: definition.

### FP ( d -- f )

usage: 0.034 FP -- places 0.034 on FP stack

*Source:* block 110, line 3; kind: definition.

### F# ( $ -- f )

INPUT STUFF.

*Source:* block 110, line 7; kind: definition.

### % ( -- )

state smart FP input: % 12.4

*Source:* block 110, line 8; kind: definition.

### 10E ( useage: 12.4 10E 3 -- places 12.4E3 on FP stack )

INPUT STUFF.

*Source:* block 110, line 11; kind: definition.

### CHEBY ( x, table-addr -- cheby[x] )

Floating-point Ln by Chebyshev series polynomials  11/25/84.

*Source:* block 111, line 6; kind: definition.

### F, ( -- )

Floating-point Ln by Chebyshev series polynomials  11/25/84.

*Source:* block 111, line 13; kind: definition.

### EXPO ( -- )

Floating-point Ln by Chebyshev series polynomials  11/25/84.

*Source:* block 111, line 14; kind: definition.

### MANT ( -- )

Floating-point Ln by Chebyshev series polynomials  11/25/84.

*Source:* block 111, line 16; kind: definition.

### LNTABLE ( -- addr )

Variable used by natural log by chebyshev series.

*Source:* block 112, line 6; kind: variable.

### FFLN ( r -- ln{r} )

Natural log by Chebyshev series.

*Source:* block 112, line 11; kind: definition.

### ATANTABLE ( -- addr )

Variable used by floating-point arctan by chebyshev series          11/26/84.

*Source:* block 113, line 4; kind: variable.

### FATAN ( fp-tan -- fp-rad )

Floating-point arctan by Chebyshev series          11/26/84.

*Source:* block 113, line 8; kind: definition.

### F**N ( f n -- f2 )

FP MATH STUFF.

*Source:* block 114, line 6; kind: definition.

### *10N ( n | F -- F2 )

FP MATH STUFF.

*Source:* block 114, line 14; kind: definition.

### SETX ( x -- )

x={x-1}/{x+1}

*Source:* block 115, line 5; kind: definition.

### (LN) ( x1 -- x2 )

FPMATH DEFINITIONS.

*Source:* block 115, line 8; kind: definition.

### (+LN) ( x1 -- x2 )

counter on ret stack

*Source:* block 115, line 15; kind: definition.

### (-LN) ( x1 -- x2 )

natural log      DRJ.

*Source:* block 116, line 4; kind: definition.

### FLN ( x1 -- x2 )

natural log      DRJ.

*Source:* block 116, line 9; kind: definition.

### (EXP) ( x1 -- x2 )

more FP words.

*Source:* block 118, line 5; kind: definition.

### (FEXP) ( x1 -- x2 )

MATH STUFF.

*Source:* block 119, line 5; kind: definition.

### FEXP ( x1 -- x2 )

MATH STUFF.

*Source:* block 119, line 7; kind: definition.

### F** ( -- )

X^Y

*Source:* block 119, line 13; kind: definition.

### FSQRT ( fp -- fp-sqrt )

SQUARE ROOT BY NEWTON'S METHOD.

*Source:* block 120, line 6; kind: definition.

### FIX ( f -- d ; with rounding )

CONSTANTS.

*Source:* block 121, line 10; kind: definition.

### XPUSH ( fp -- )

USER STACK FOR FLOATING POINT NUMBERS.

*Source:* block 122, line 4; kind: definition.

### XPOP ( -- fp )

USER STACK FOR FLOATING POINT NUMBERS.

*Source:* block 122, line 5; kind: definition.

### XGET[] ( n -- fp )

USER STACK FOR FLOATING POINT NUMBERS.

*Source:* block 122, line 6; kind: definition.

### XCLEAR ( -- )

USER STACK FOR FLOATING POINT NUMBERS.

*Source:* block 122, line 7; kind: definition.

### XPUT[] ( fp n -- )

USER STACK FOR FLOATING POINT NUMBERS.

*Source:* block 122, line 8; kind: definition.

### X@ ( -- fp )

USER STACK FOR FLOATING POINT NUMBERS.

*Source:* block 122, line 9; kind: definition.

### X'@ ( -- fp )

USER STACK FOR FLOATING POINT NUMBERS.

*Source:* block 122, line 10; kind: definition.

### INT ( f -- d )

USER STACK FOR FLOATING POINT NUMBERS.

*Source:* block 122, line 11; kind: definition.

### (FSIN11) ( x -- X2 )

F1.0 6 S>F F/ FCONSTANT INV3   F1.0 120 S>F F/ FCONSTANT INV5.

*Source:* block 123, line 8; kind: definition.

### (FSIN) ( -- )

FSIN11

*Source:* block 123, line 15; kind: definition.

### SINARG ( x1 -- x2 ;; -- flag )

SINARG AND FSIN.

*Source:* block 124, line 4; kind: definition.

### FSIN ( x1 -- x2 )

SINARG AND FSIN.

*Source:* block 124, line 9; kind: definition.

### FCOS ( f1 -- f2 )

TRIG.

*Source:* block 126, line 4; kind: definition.

### FTAN ( f1 -- f2 )

TRIG.

*Source:* block 126, line 5; kind: definition.

### FACOS ( f1 -- f2 )

TRIG.

*Source:* block 126, line 7; kind: definition.

### FASIN ( f1 -- f2 )

TRIG.

*Source:* block 126, line 15; kind: definition.

### FGAMMA ( x1 -- x2 )

Gamma Function -- using Stirling's Approximation.

*Source:* block 132, line 9; kind: definition.

### N$ ( -- addr )

Remove the non-numeric components of a string.

*Source:* block 135, line 5; kind: string.

### -EXTRA ( A N -- A2 N2 )

Remove the non-numeric components of a string.

*Source:* block 135, line 7; kind: definition.

### S>DBL ( a n -- d )

String to number conversion.

*Source:* block 136, line 4; kind: definition.

### S>INT ( adr n -- n )

S>DBL DROP

*Source:* block 136, line 9; kind: commented-out definition, definition.

### NL$ ( -- addr )

Split an FP string into double$, NL$, and exponent$, NR$.

*Source:* block 137, line 4; kind: string.

### E$ ( -- addr )

Split an FP string into double$, NL$, and exponent$, NR$.

*Source:* block 137, line 5; kind: string.

### 0$ ( -- addr )

Split an FP string into double$, NL$, and exponent$, NR$.

*Source:* block 137, line 6; kind: string.

### DOT$ ( -- addr )

Split an FP string into double$, NL$, and exponent$, NR$.

*Source:* block 137, line 7; kind: string.

### FPSPLIT$ ( a1 -- )

Split an FP string into double$, NL$, and exponent$, NR$.

*Source:* block 137, line 9; kind: definition.

### S>FLOAT ( -- )

a n

*Source:* block 138, line 3; kind: definition.

### FP# ( $ -- x )

String to floating point number.

*Source:* block 138, line 8; kind: definition.

### F% ( -- )

state smart FP input: % 12.4

*Source:* block 138, line 10; kind: definition.

### -FROT ( -- )

( Matrix words modified form FSL )  FPMATH DEFINITIONS.

*Source:* block 145, line 4; kind: definition.

### F2DUP ( -- )

( Matrix words modified form FSL )  FPMATH DEFINITIONS.

*Source:* block 145, line 5; kind: definition.

### F2DROP ( -- )

( Matrix words modified form FSL )  FPMATH DEFINITIONS.

*Source:* block 145, line 6; kind: definition.

### IARRAY ( n -- )

( Matrix words modified form FSL )  FPMATH DEFINITIONS.

*Source:* block 145, line 12; kind: definition.

### IMATRIX ( n m -- )

( Matrix words modified form FSL )  FPMATH DEFINITIONS.

*Source:* block 145, line 15; kind: definition.

### FARRAY ( n -- )

FSL LIBRARY ADDITIONS   MODIFIED TO HOLD SIZE.

*Source:* block 146, line 4; kind: definition.

### INDEX ( addr n -- addr[n] )

one based

*Source:* block 146, line 7; kind: definition.

### FMATRIX ( n m -- )

FSL LIBRARY ADDITIONS   MODIFIED TO HOLD SIZE.

*Source:* block 146, line 10; kind: definition.

### INDICES ( adr i j -- adr[i][j] )

one based

*Source:* block 146, line 14; kind: definition.

### IJ> ( adr i j -- adr[i][j] )

FSL LIBRARY ADDITIONS   MODIFIED TO HOLD SIZE.

*Source:* block 146, line 17; kind: definition.

### PRINT-WIDTH ( -- addr )

Variable used by fsl utilities.

*Source:* block 147, line 3; kind: variable.

### ARRAY-SIZE ( -- n )

FSL UTILITIES.

*Source:* block 147, line 5; kind: definition.

### FARRAY-PRINT ( ADR -- )

FSL UTILITIES.

*Source:* block 147, line 7; kind: definition.

### FARRAY-COPY ( scr dest -- )

FSL UTILITIES.

*Source:* block 147, line 11; kind: definition.

### FARRAY-PUT ( a -- )

FSL UTILITIES.

*Source:* block 147, line 14; kind: definition.

### MAT-M ( a -- m_rows )

FSL UTILITIES MODIFICATION AND ADDITIONS.

*Source:* block 148, line 4; kind: definition.

### MAT-N ( a -- n_cols )

FSL UTILITIES MODIFICATION AND ADDITIONS.

*Source:* block 148, line 5; kind: definition.

### MAT-SIZE ( -- )

a - r c

*Source:* block 148, line 6; kind: definition.

### FMATRIX-PRINT ( ADR -- )

FSL UTILITIES MODIFICATION AND ADDITIONS.

*Source:* block 148, line 8; kind: definition.

### FMATRIX-COPY ( scr dest -- )

FSL UTILITIES MODIFICATION AND ADDITIONS.

*Source:* block 148, line 12; kind: definition.

### FMATRIX-PUT ( adr -- )

FSL UTILITIES MODIFICATION AND ADDITIONS.

*Source:* block 148, line 16; kind: definition.

### MAT-RESIZE ( r c a -- )

resize matrix a

*Source:* block 149, line 4; kind: definition.

### CXY ( A B ii kk -- | -- x )

Matrix Multiplication.  User stack used ( >U U> U@ U'@.

*Source:* block 150, line 4; kind: definition.

### MAT* ( a b c -- )

a b

*Source:* block 150, line 10; kind: definition.

### TRANSPOSE ( A B -- )

Matrix transpose.

*Source:* block 151, line 4; kind: definition.

### TRXY ( A TOLD I J -- | -- X )

Calculate for one ij element

*Source:* block 152, line 4; kind: definition.

### TRANSFORM ( TNEW A TOLD -- )

Matrix coordinate transformation  3x3.

*Source:* block 152, line 12; kind: definition.

### ZEROIT ( M i j -- )

-- FTHETA

*Source:* block 153, line 5; kind: definition.

### 3[I] ( M -- )

FIND EIGEN VALUES OF SYMMETRIC 3x3 MATRIX.

*Source:* block 153, line 12; kind: definition.

### ROT[] ( M i j -- )

FTHETA --

*Source:* block 154, line 6; kind: definition.

### SWEEP ( A T TNEW -- )

Jabcobi sweep to find eigen values.

*Source:* block 155, line 6; kind: definition.

### EIGEN3 ( A[] T[] TNEW[] -- )

Principal stresses.

*Source:* block 156, line 6; kind: definition.

### DASRN ( -- )

d1 n -> d2

*Source:* block 159, line 6; kind: definition.

### DLSRN ( -- )

d1 n -> d2

*Source:* block 159, line 10; kind: definition.

### DLSLN ( -- )

d1 n -> d2

*Source:* block 159, line 14; kind: definition.

### EXCHANGE ( R1 R2 ADR -- )

Gauss - Jordan Solver.

*Source:* block 160, line 6; kind: definition.

### NORMALIZE ( n a -- )

Matrix row normalization for row echelon form.

*Source:* block 161, line 6; kind: definition.

### REDUCE ( r1 r2 a -- )

Matrix - zero out a row for row echelon reduction.

*Source:* block 162, line 4; kind: definition.

### R-DOWN ( n a -- )

Matrix reduction down and up for triangle forms.

*Source:* block 163, line 5; kind: definition.

### R-UP ( n a -- )

Matrix reduction down and up for triangle forms.

*Source:* block 163, line 10; kind: definition.

### DET ( a -- )

-- x

*Source:* block 164, line 4; kind: definition.

### MAT-COMBINE ( a1 a2 a3 -- )

Create agumented matrix for general solutions.

*Source:* block 165, line 4; kind: definition.

### IROW ( -- addr )

Variable used by pivot.

*Source:* block 166, line 6; kind: variable.

### PIVOT ( n a -- )

PIVOT.

*Source:* block 166, line 7; kind: definition.

### MAT-EXTRACT ( a1 a2 -- )

Extract the non-square part of augment matrix a1.

*Source:* block 167, line 4; kind: definition.

### GAUSS-JORDAN ( A -- )

Gauss-Jordan reduction of an augmented matrix.

*Source:* block 168, line 5; kind: definition.

### MAT-IDENITY ( a -- a )

initilize to the idenity matrix

*Source:* block 169, line 4; kind: definition.

### MAT-INVERSE ( a b -- )

Matrix Inverse via Gauss-Jordan.

*Source:* block 169, line 12; kind: definition.

### MAT+ ( a b c -- )

MAT+.

*Source:* block 170, line 4; kind: definition.

### MAT- ( a b c -- )

MAT-.

*Source:* block 171, line 4; kind: definition.

### MAT[*] ( a b -- )

float --

*Source:* block 172, line 4; kind: definition.

### ZERO-MAT ( a -- )

Multiply each element by float number.

*Source:* block 172, line 11; kind: definition.

### VINDEX ( n -- a )

VECTORs AS  3 1 COLUMN MATRIX.

*Source:* block 173, line 4; kind: definition.

### VDOT ( A B -- )

-- float

*Source:* block 173, line 6; kind: definition.

### VCROSS ( a b c -- )

PUSH.

*Source:* block 174, line 2; kind: definition.

### VNORM ( a -- )

-- float

*Source:* block 175, line 4; kind: definition.

### VECTOR ( -- )

VNORM.

*Source:* block 175, line 11; kind: definition.

### GRAPHICS ( -- )

Vocabulary.

*Source:* block 180, line 3; kind: vocabulary.

### DOT ( color x y -- )

( CGA GRAPHICS DEFINITIONS )   FORTH DEFINITIONS.

*Source:* block 180, line 8; kind: code definition.

### COLOR ( -- addr )

Variable used by ( cga graphics definitions )   forth definitions.

*Source:* block 180, line 11; kind: variable.

### PDOT ( x y -- )

( CGA GRAPHICS DEFINITIONS )   FORTH DEFINITIONS.

*Source:* block 180, line 13; kind: definition.

### TABLE ( -- )

... N -> , CREATE 'TABLE' DATA TYPE

*Source:* block 181, line 4; kind: definition.

### S180 ( -- )

N -> N RETURNS SINE 0-180 DEGREES

*Source:* block 182, line 3; kind: definition.

### ISIN ( -- )

N -> SINE RETURN SINE OF ANY NO. OF DEGREES

*Source:* block 182, line 8; kind: definition.

### ICOS ( -- )

N -> COSINE

*Source:* block 182, line 15; kind: definition.

### INCR ( -- addr )

Variable used by graphics, cont.: line.

*Source:* block 183, line 5; kind: variable.

### 4DUP ( -- )

graphics, cont.: LINE.

*Source:* block 183, line 6; kind: definition.

### LINE ( x1 y1 x2 y2 -- )

graphics, cont.: LINE.

*Source:* block 184, line 3; kind: definition.

### WITHIN ( x i f -- x' ; i<=x<=f )

Turtle graphics: LEFT, RIGHT, MOVE.

*Source:* block 185, line 3; kind: definition.

### TURX ( -- addr )

Variable used by turtle graphics: left, right, move.

*Source:* block 185, line 4; kind: variable.

### TDIR ( -- addr )

Variable used by turtle graphics: left, right, move.

*Source:* block 185, line 5; kind: variable.

### GOTO! ( x y -- )

Turtle graphics: LEFT, RIGHT, MOVE.

*Source:* block 185, line 6; kind: definition.

### +GOTO ( -- )

Turtle graphics: LEFT, RIGHT, MOVE.

*Source:* block 185, line 10; kind: definition.

### PUTRC ( r c -- )

More Graphing Words.

*Source:* block 186, line 5; kind: definition.

### GETRC ( -- r c )

More Graphing Words.

*Source:* block 186, line 6; kind: definition.

### WCHAR ( -- n )

Constant used by more graphing words.

*Source:* block 186, line 9; kind: constant.

### XPOS ( -- addr )

Variable used by more graphing words.

*Source:* block 186, line 10; kind: variable.

### RC2XY ( r c -- x y )

More Graphing Words.

*Source:* block 186, line 12; kind: definition.

### RCDOT ( RX CY -- )

More Graphing Words.

*Source:* block 186, line 16; kind: definition.

### GX1 ( -- n )

GRAPHICS DEFINITIONS.

*Source:* block 187, line 3; kind: definition.

### GY1 ( -- n )

GRAPHICS DEFINITIONS.

*Source:* block 187, line 3; kind: definition.

### GX2 ( -- n )

GRAPHICS DEFINITIONS.

*Source:* block 187, line 4; kind: definition.

### GY2 ( -- n )

GRAPHICS DEFINITIONS.

*Source:* block 187, line 4; kind: definition.

### BOX ( X1 Y1 X2 Y2 -- )

GRAPHICS DEFINITIONS.

*Source:* block 187, line 6; kind: definition.

### BKSP ( -- )

GRAPHICS DEFINITIONS.

*Source:* block 188, line 5; kind: definition.

### GCUR ( -- )

GRAPHICS DEFINITIONS.

*Source:* block 188, line 6; kind: definition.

### XCUR ( -- )

GRAPHICS DEFINITIONS.

*Source:* block 188, line 7; kind: definition.

### CLS2 ( -- )

GRAPHICS DEFINITIONS.

*Source:* block 188, line 9; kind: definition.

### CGA-KEY ( -- c )

KEY

*Source:* block 188, line 10; kind: definition.

### CGA2 ( -- )

GRAPHICS DEFINITIONS.

*Source:* block 188, line 14; kind: definition.

### MONO2 ( -- )

KEY

*Source:* block 188, line 15; kind: definition.

### CGA ( -- )

switches to the graphics screen

*Source:* block 189, line 10; kind: code definition, help.

### MONO ( -- )

returns to the text screen

*Source:* block 189, line 11; kind: code definition, help.

### HOME ( -- )

moves the turtle to the center of the screen

*Source:* block 190, line 4; kind: definition, help.

### PEN-UP ( -- )

do not draw when the turtle moves

*Source:* block 190, line 5; kind: definition, help.

### PEN-DOWN ( -- )

draw when the turtle moves

*Source:* block 190, line 6; kind: definition, help.

### MOVE ( n -- )

move the turtle ( n can be either positive

*Source:* block 190, line 8; kind: definition, help.

### RIGHT ( n -- )

rotate the turtle n-degrees counter clock-wise

*Source:* block 190, line 11; kind: definition, help.

### LEFT ( n -- )

roatate the turtle n-degrees clock-wise

*Source:* block 190, line 12; kind: definition, help.

### CIRCLE ( -- )

draw a circle in the center of the screen

*Source:* block 191, line 7; kind: definition.

### SQUARE ( -- )

graphics example.

*Source:* block 191, line 10; kind: definition.

### (FSIN9) ( x -- sinx )

Definition from block listing.

*Source:* block 204, line 4; kind: definition.

## Review notes

These entries had no explicit stack picture in the source or are syntax-dependent.

| Name | Source | Current description |
|---|---:|---|
| `0<>` | 12:15 | COMMONLY NEEDED WORDS   1/1. |
| `(")` | 15:4 | moves text in definition to PAD |
| `["` | 15:8 | get text in definitions, move to pad at exec |
| `(AB")` | 15:11 | ABORT". |
| `+PLACE` | 20:15 | a n a2; append count string to a2 |
| `TAB` | 22:6 | utilities:  WORDS. |
| `CASE` | 29:3 | DR. EAKER'S CASE:     CASE ... OF ... ENDOF ... ENDCASE. |
| `OF` | 29:7 | XOF |
| `ENDOF` | 29:8 | DR. EAKER'S CASE:     CASE ... OF ... ENDOF ... ENDCASE. |
| `ENDCASE` | 29:10 | DR. EAKER'S CASE:     CASE ... OF ... ENDOF ... ENDCASE. |
| `TEST` | 29:14 | DR. EAKER'S CASE:     CASE ... OF ... ENDOF ... ENDCASE. |
| `MYLOOP` | 35:7 | RECURSION  -- MYSELF. |
| `ODDLOOP` | 35:10 | RECURSION  -- MYSELF. |
| `FACTORIAL` | 35:16 | RECURSION  -- MYSELF. |
| `DOQUOTE` | 36:3 | AFTER (.") |
| `DOLIT` | 36:7 | AFTER LIT, BRANCHES, AND (LOOP)S |
| `DOWORD` | 37:3 | MAIN UNTHREADER |
| `UNTHREAD` | 38:3 | USAGE: UNTHREAD WORD |
| `"` | 38:6 | UNTHREAD VERSION 2 / SCREEN 3 OF 3. |
| `TO-PAD` | 39:8 | Copy screens to PAD    1/1. |
| `FROM-PAD` | 39:13 | Copy screens to PAD    1/1. |
| `T10` | 60:3 | 8086 ASSEMBLER                                     10/26/82. |
| `T11` | 60:4 | ALL OTHER |
| `T12` | 60:5 | AAD, AAM, |
| `T13` | 60:7 | 8086 ASSEMBLER                                     10/26/82. |
| `T14` | 60:9 | 8086 ASSEMBLER                                     10/26/82. |
| `T15` | 60:12 | 8086 ASSEMBLER                                     10/26/82. |
| `T16` | 60:14 | 8086 ASSEMBLER                                     10/26/82. |
| `T17` | 60:16 | 8086 ASSEMBLER                                     10/26/82. |
| `T18` | 61:4 | 8086 ASSEMBLER                                     09/24/83. |
| `T19` | 61:7 | 8086 ASSEMBLER                                     09/24/83. |
| `T21` | 61:10 | 8086 ASSEMBLER                                     09/24/83. |
| `T22` | 62:4 | 8086 ASSEMBLER                                     05/08/84. |
| `T23` | 62:10 | 8086 ASSEMBLER                                     05/08/84. |
| `T24` | 62:15 | 8086 ASSEMBLER                                     05/08/84. |
| `T31` | 63:5 | 8086 ASSEMBLER                                     09/24/82. |
| `T32` | 64:4 | 8086 ASSEMBLER                                     09/24/83. |
| `T33` | 64:11 | AND, OR, XOR, |
| `T34` | 65:5 | 8086 ASSEMBLER                                     09/24/82. |
| `T41` | 66:5 | 8086 ASSEMBLER                                     04/21/84. |
| `T42` | 67:5 | 8086 ASSEMBLER                                     04/21/82. |
| `T43` | 67:15 | 8086 ASSEMBLER                                     04/21/82. |
| `T51` | 68:5 | 8086 ASSEMBLER                                     09/24/82. |
| `A-MSG` | 71:3 | 8086 ASSEMBLER                                     09/24/83. |
| `OFFSET16,` | 71:16 | 8086 ASSEMBLER                                     09/24/83. |
| `NOT` | 72:3 | 8086 ASSEMBLER    <LOAD THIS AS LAST ASM SCR !>    06/05/84. |
| `END-CODE` | 72:13 | 8086 ASSEMBLER    <LOAD THIS AS LAST ASM SCR !>    06/05/84. |
| `XH` | 73:9 | ASSEMBLER  ADDITIONS  - not yet incorporated       04/06/84. |
| `XL` | 73:9 | ASSEMBLER  ADDITIONS  - not yet incorporated       04/06/84. |
| `BORDER` | 76:8 | SCREEN EDITOR CONTINUED       DRJ. |
| `ED` | 79:16 | EDITOR        drj. |
| `F@` | 95:4 | floating point aliases. |
| `F!` | 95:5 | floating point aliases. |
| `FCONSTANT` | 95:7 | floating point aliases. |
| `FVARIABLE` | 95:8 | floating point aliases. |
| `FTRUNC` | 108:10 | Flaoting-point input                      11/26/84 08/03/82. |
| `FLOOR` | 108:11 | Flaoting-point input                      11/26/84 08/03/82. |
| `FROUND` | 108:12 | Flaoting-point input                      11/26/84 08/03/82. |
| `M>` | 109:4 | floating point input  FCONVERT. |
| `M<` | 109:5 | floating point input  FCONVERT. |
| `F.` | 109:14 | floating point input  FCONVERT. |
| `%` | 110:8 | state smart FP input: % 12.4 |
| `F,` | 111:13 | Floating-point Ln by Chebyshev series polynomials  11/25/84. |
| `EXPO` | 111:14 | Floating-point Ln by Chebyshev series polynomials  11/25/84. |
| `MANT` | 111:16 | Floating-point Ln by Chebyshev series polynomials  11/25/84. |
| `F**` | 119:13 | X^Y |
| `(FSIN)` | 123:15 | FSIN11 |
| `S>FLOAT` | 138:3 | a n |
| `F%` | 138:10 | state smart FP input: % 12.4 |
| `-FROT` | 145:4 | ( Matrix words modified form FSL )  FPMATH DEFINITIONS. |
| `F2DUP` | 145:5 | ( Matrix words modified form FSL )  FPMATH DEFINITIONS. |
| `F2DROP` | 145:6 | ( Matrix words modified form FSL )  FPMATH DEFINITIONS. |
| `MAT-SIZE` | 148:6 | a - r c |
| `DASRN` | 159:6 | d1 n -> d2 |
| `DLSRN` | 159:10 | d1 n -> d2 |
| `DLSLN` | 159:14 | d1 n -> d2 |
| `TABLE` | 181:4 | ... N -> , CREATE 'TABLE' DATA TYPE |
| `S180` | 182:3 | N -> N RETURNS SINE 0-180 DEGREES |
| `ISIN` | 182:8 | N -> SINE RETURN SINE OF ANY NO. OF DEGREES |
| `ICOS` | 182:15 | N -> COSINE |
| `4DUP` | 183:6 | graphics, cont.: LINE. |
| `+GOTO` | 185:10 | Turtle graphics: LEFT, RIGHT, MOVE. |
| `CGA2` | 188:14 | GRAPHICS DEFINITIONS. |
| `MONO2` | 188:15 | KEY |

Assembler mnemonic entries without explicit stack pictures: **82**.
