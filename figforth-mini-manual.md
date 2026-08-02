# FIG-FORTH Mini Manual

## 1. Overview

This is a modified 8086 FIG-FORTH system with support for both DOS-hosted and self-booting use. It includes block storage, a small line editor, optional full-screen editor, vectored I/O hooks, simple multitasking support, CGA graphics, floating-point math, matrix/vector words, and an 8086 Forth assembler.

The system is still recognizably FIG-FORTH: most work is done through the Forth dictionary, block screens, and saved system images.

---

## 2. Starting and Block Storage

### DOS-hosted use

When running under DOS, select DOS block-file access with:

```forth
DOS-BLOCKS
```

The system prompts for the name of an existing screen/block file, for example:

```text
MYFORTH.BLK
```

The file must already exist.

### Self-booting or floppy/block use

To switch to direct floppy block access, use:

```forth
FORTH-BLOCKS
```

In this mode, blocks are accessed through ROM/BIOS calls rather than DOS. DOS is not used. This is mainly for the self-booting version or for direct floppy access.

### Listing available words

To list available words:

```forth
VLIST
```

Press any key to continue through the listing. Press `Q` to quit.

---

## 3. Blocks, Screens, and Loading

Forth source is normally stored in numbered screen blocks.

Common block commands:

```forth
n LIST        \ list screen block n and make it current
n LOAD        \ load Forth source from block n
L             \ list the current screen
N L           \ list the next screen and make it current
B L           \ list the previous screen and make it current
WIPE          \ clear the current screen
UPDATE        \ mark the current screen as changed
FLUSH         \ save changed screens
n1 n2 COPY    \ copy screen block n1 to screen block n2
```

When editing or changing blocks, remember:

```forth
UPDATE FLUSH
```

`UPDATE` marks the block as modified. `FLUSH` writes modified blocks back to storage.

### Loading optional packages

The base image does not necessarily contain every extension described later in
this manual. Load the required package from `MYFORTH.BLK` before using its
words.

```forth
10 LOAD     \ general extensions
25 LOAD     \ FIGDOS and RAM-disk support
50 LOAD     \ full 8086 assembler
74 LOAD     \ cursor and screen-control support
75 LOAD     \ full-screen editor; continues through block 79
86 LOAD     \ floating-point package entry, including required assembler support
145 LOAD    \ base matrix and eigenvalue routines
159 LOAD    \ Gauss-Jordan, inverse, and vector routines
180 LOAD    \ CGA and turtle graphics
```

Only load the packages needed for the current session. Some package entry
blocks continue automatically through following screens.

---

## 4. Saving the System

### DOS-hosted save

When running under DOS:

```forth
SAVE-FORTH
```

The system prompts for an output file name, for example:

```text
MYFORTH.COM
```

### Self-booting save

For the standalone/self-booting system, follow the instructions stored in the `MYFORTH` screen files. In the standalone case, the image must be written back through the block/disk mechanism rather than through DOS file services.

---

## 5. Turnkey Applications

A turnkey application is made by defining the application word, storing its execution token in the boot vector, protecting the dictionary with `FENCE`, and saving the system.

The following example uses `SAVE-FORTH` and therefore applies to the
DOS-hosted version:

Example:

```forth
: TEST  ." does my application" ;

' TEST CFA @BOOT !
HERE FENCE !
SAVE-FORTH
```

After saving and restarting the DOS-hosted image, the system will run `TEST`
at startup. Standalone systems must be saved through the block/disk mechanism
described in the `MYFORTH` screens.

---

## 6. FIGDOS Vocabulary

The `FIGDOS` vocabulary contains disk, RAM-disk, and system utility words.

```forth
FIGDOS DEFINITIONS
```

Useful words:

```forth
A:          \ use A: drive for block access
RAM:        \ use RAM drive for block access
CLEAR-RAM   \ clear RAM drive; useful for standalone systems
DIR         \ list the directory block
.MEM        \ display current system memory use
TO-RAM      \ prompt to copy disk blocks to RAM
FROM-RAM    \ prompt to copy RAM blocks back to disk
TO-PAD      \ prompt to copy selected blocks to PAD
FROM-PAD    \ prompt to copy selected blocks from PAD
```

`TO-RAM` and `FROM-RAM` are the safer high-level way to move block images between disk and RAM. `TO-PAD` and `FROM-PAD` are useful for copying a smaller number of blocks.

---

## 7. Line Editor

A small line editor is included.

Basic commands:

```forth
n T       \ type line n of the current screen and make it current
P text    \ replace the current line with text
U text    \ insert text under the current line and make it current
H n       \ hold line n in PAD
V n       \ paste PAD into line n
```

Screen navigation and block commands:

```forth
L         \ list current screen
N         \ next screen
B         \ previous screen
WIPE      \ clear current screen
```

Cursor-oriented line editing:

```forth
EE        \ show cursor line
CC text   \ replace text at cursor
RT text   \ move cursor right by length of text
LT text   \ move cursor left by length of text
UP        \ move cursor up one line
DN        \ move cursor down one line
XX        \ delete current line
SS        \ spread/insert a blank line
II text   \ insert text
DD text   \ delete by length of text
BK text   \ backspace by length of text
FF text   \ find text in current line
NN        \ find next occurrence in current screen
```

---

## 8. Full-Screen Editor

Load the optional cursor support and screen editor with:

```forth
74 LOAD     \ cursor and screen-control support
75 LOAD     \ screen editor; continues through block 79
```

The simplest way to edit a block is:

```forth
n ED        \ clear the paste buffer and edit block n
```

The lower-level `EDIT` word is in the `SEDITOR` vocabulary:

```forth
SEDITOR
n EDIT
```

Editor keys:

```text
^E    up
^X    down
^S    left
^D    right
^G    delete character
^Y    delete line
^N    insert line from buffer above cursor
^R    next screen
^C    previous screen
^Q    quit
^P    copy line to buffer
^H    backspace
^I    toggle insert/overstrike mode
^Z    update block
```

Screen and cursor support words:

```forth
CLEARCRT   \ clear screen
GOTOXY     \ x y -- ; place cursor
GETXY      \ -- x y ; get cursor position
CURSOR     \ n -- ; change cursor shape
CLS        \ clear screen and home cursor
```

---

## 9. Vectored I/O and Cooperative Multitasking

The I/O words are vectored. Each normal I/O word calls `PAUSE`, allowing simple cooperative multitasking.

Vectored words:

```forth
EMIT          \ uses CFA stored in @EMIT
KEY           \ uses CFA stored in @KEY
CR            \ uses CFA stored in @CR
BLOCK-READ    \ uses CFA stored in @BLKRD
BLOCK-WRITE   \ uses CFA stored in @BLKWRT
PAUSE         \ uses CFA stored in @PAUSE
```

Default primitive words:

```forth
(EMIT)   (KEY)   (CR)   F-RD   F-WR
```

Normally, `@PAUSE` points to `NOOP`.

When writing a new `PAUSE` word, use only the primitive I/O words inside it: `(KEY)`, `(EMIT)`, and `(CR)`. Do not call the vectored `KEY`, `EMIT`, or `CR` inside `PAUSE`, or the system may recurse unexpectedly.

Example:

```forth
: NEWKEY ( -- n )
   BEGIN PAUSE ?TERMINAL UNTIL
   (KEY) ;

' NEWKEY CFA @KEY !

0 VARIABLE FLAG
0 VARIABLE COUNTER

: MYTASK ( -- )
   FLAG @ IF 1 COUNTER +! THEN ;

' MYTASK CFA @PAUSE !

: TEST
   100 1 DO
      CR I . COUNTER @ .
   LOOP ;

1 FLAG !
TEST

0 FLAG !
TEST
```

When `FLAG` is nonzero, `MYTASK` runs in the background through `PAUSE`.

---

## 10. CGA Graphics

Load the graphics package with:

```forth
180 LOAD
```

The system includes simple 640×200 monochrome CGA graphics.

```forth
CGA       \ switch to graphics screen
MONO      \ return to text screen
```

Primitive graphics:

```forth
PDOT      \ x y -- ; plot a point
LINE      \ x1 y1 x2 y2 -- ; draw a line
BOX       \ x1 y1 x2 y2 -- ; draw a box
```

Turtle graphics:

```forth
HOME       \ move turtle to center of screen
PEN-UP     \ move without drawing
PEN-DOWN   \ draw while moving
MOVE       \ n -- ; move turtle, n may be positive or negative
RIGHT      \ n -- ; rotate heading counterclockwise
LEFT       \ n -- ; rotate heading clockwise
```

Example:

```forth
CGA

: CIRCLE
   36 0 DO
      5 MOVE
      10 RIGHT
   LOOP ;

: SQUARE
   4 0 DO
      30 MOVE
      90 LEFT
   LOOP ;

CIRCLE
HOME
SQUARE
```

Text cursor and graphics conversion words:

```forth
PUTRC     \ r c -- ; move text cursor to row/column
GETRC     \ -- r c ; get text cursor row/column
RC2XY     \ r c -- x y ; convert row/column to graphics x/y
RCDOT     \ r c -- ; plot dot at text row/column position
CGA2      \ switch to CGA with modified KEY entry
MONO2     \ return to text and restore original KEY
```

---

## 11. Floating-Point Math

Load the floating-point package with:

```forth
86 LOAD
```

Floating-point words are in the `FPMATH` vocabulary.

```forth
FPMATH DEFINITIONS
```

A floating-point value uses two cells. Precision is approximately six decimal digits. The useful range is roughly:

```text
1E-15 to 1E15
```

### Entering floating-point numbers

Using `FP`:

```forth
134.23 FP
```

Using `10E` with a decimal exponent:

```forth
134.23 10E -2
```

Using `%`, which is state-smart and can be used inside colon definitions:

```forth
% 234.45
```

Example:

```forth
EXT FPMATH DEFINITIONS

: TEST
   % 1.0
   % 3.0
   F/
   E. ;
```

This prints approximately:

```text
3.33333E-1
```

### Printing and conversion

```forth
E.       \ print top FP value using E notation
F.       \ same style of FP print
S>F      \ n -- ; convert single integer to FP stack
D>F      \ d -- ; convert double integer to FP stack
F>D      \ -- d ; convert FP value to double integer
FIX      \ -- d ; convert FP value to rounded double integer
```

### Floating-point variables and constants

```forth
FVARIABLE XX

% 23.3 XX F!
XX F@ E.
```

```forth
% 3.14 FCONSTANT PI
PI E.
```

### Mathematical functions

```forth
FLN       \ natural logarithm
FEXP      \ e^x
FSIN      \ sine, radians
FCOS      \ cosine, radians
FTAN      \ tangent, radians
FASIN     \ inverse sine, radians
FACOS     \ inverse cosine, radians
FATAN     \ inverse tangent, radians
FSQRT     \ square root
F**       \ x y -- x^y
F**N      \ x n -- x^n, where n is an integer
```

Example:

```forth
% 2.5  % 0.3  F**  E.
```

This prints approximately:

```text
1.31638E0
```

### Extra floating-point stack

The system includes an auxiliary floating-point stack, useful when writing longer FP definitions.

```forth
XPUSH       \ move top FP value to X-stack
XPOP        \ move top X-stack value back to FP stack
n XGET[]    \ copy nth X-stack value to FP stack; 0 is top
XCLEAR      \ clear X-stack
```

---

## 12. Matrix and Vector Math

Load the base matrix routines and the later linear-algebra extensions with:

```forth
145 LOAD
159 LOAD
```

Matrix words are in `FPMATH`.

Basic size words:

```forth
INTEGER     \ -- n ; cell size of integer
DOUBLE      \ -- n ; size of double number
FLOAT       \ -- n ; size of floating-point number
```

Creating arrays and matrices:

```forth
IARRAY      \ n -- ; create integer array
IMATRIX     \ r c -- ; create integer matrix
FARRAY      \ n -- ; create FP array
FMATRIX     \ r c -- ; create FP matrix
```

Indexing:

```forth
INDEX       \ a n -- addr[n] ; one-based
INDICES     \ a i j -- addr[i][j] ; one-based
IJ>         \ a i j -- addr[i][j]
ARRAY-SIZE  \ -- n
```

Matrix information:

```forth
MAT-M       \ a -- rows
MAT-N       \ a -- cols
MAT-SIZE    \ a -- r c
MAT-RESIZE  \ r c a -- ; resize matrix
```

Matrix I/O:

```forth
FARRAY-PRINT
FARRAY-COPY
FARRAY-PUT

FMATRIX-PRINT
FMATRIX-COPY
FMATRIX-PUT
```

Matrix operations:

```forth
MAT*        \ A B C -- ; C = A*B
MAT+        \ A B C -- ; C = A+B
MAT-        \ A B C -- ; C = A-B
MAT[*]      \ A B -- ; FP k on stack, B = k*A
TRANSPOSE   \ A B -- ; B = A'
ZERO-MAT    \ A -- ; initialize matrix to zero
```

Linear algebra words:

```forth
DET           \ A -- ; leaves determinant on FP stack
MAT-COMBINE   \ A B AUG -- ; create augmented matrix
PIVOT         \ n A -- ; pivot row n
GAUSS-JORDAN  \ A -- ; reduce augmented matrix
MAT-EXTRACT   \ AUG X -- ; extract non-square part
MAT-IDENTITY  \ A -- A ; initialize as identity matrix
MAT-INVERSE   \ A B -- ; B = inverse(A)
```

Vector words use 3×1 column matrices:

```forth
VECTOR     \ create 3x1 column matrix
VINDEX     \ n -- addr
VDOT       \ A B -- ; leaves dot product on FP stack
VCROSS     \ A B C -- ; C = A × B
VNORM      \ A -- ; leaves vector norm on FP stack
```

The matrix routines depend on the floating-point package. Load `86 LOAD`
before the matrix entry blocks if the floating-point words are not already
present. The principal matrix package entry points are `145 LOAD` and
`159 LOAD`, as shown above.

---

## 13. Assembler

Load the full assembler package with:

```forth
50 LOAD
```

The system includes Guy Kelly's PC-FORTH style 8086 assembler.

```forth
ASSEMBLER DEFINITIONS
```

General form:

```forth
source destination OPCODE,
```

Examples:

```forth
1 2 ADD,             \ ADD DX,CX
0 7 ) CMP,           \ CMP [DI],AX
PAD #A 0 OR,         \ OR AX,PAD
-1 # W ) MOV,        \ MOV [BX],-1
address REL JMP,     \ relative jump
segment offset FAR JMP,  \ far jump
```

Register numbers:

```text
0 = AX
1 = CX
2 = DX
3 = BX = W
4 = SP = S
5 = BP = R
6 = SI = I
7 = DI
```

Addressing operators:

```forth
)       \ register indirect
reg)    \ register indirect plus displacement
#       \ immediate
#A      \ address
BYTE    \ byte mode; default is word mode
L       \ low byte of register
H       \ high byte of register
(CL)    \ shift/rotate count in CL
(DX)    \ IN/OUT address in DX
REL     \ relative CALL or JMP
FAR     \ far CALL or JMP
CS SS DS ES   \ segment operators
```

Forth assembler code can also be entered by raw bytes:

```forth
HEX
CODE-START NEWSWAP ( n1 n2 -- n2 n1 )
   D4 C, 95 C, 04 C, 08 C, 5A C, 58 C, 52 C, 50 C,
NEXT XEND-CODE
DECIMAL
```

---

## 14. Useful Extension Words

Basic compatibility and utility words:

```forth
TRUE       \ -- 1
FALSE      \ -- 0
WORDSIZE   \ -- 2
CELLS      \ n -- n*cell
CELL+      \ n -- n+cell
CELL-      \ n -- n-cell
CHARSIZE   \ -- 1
CHARS      \ n -- n
CHAR+      \ n -- n+1
CHAR-      \ n -- n-1
MAX-N      \ -- 32767
\          \ comment to end of line
0<>        \ n -- flag
<>         \ n1 n2 -- flag
-ROLL      \ reverse ROLL
XCREATE    \ Forth-79 style CREATE
-ROT       \ n1 n2 n3 -- n3 n1 n2
ABORT"     \ flag -- ; print message and abort if true
2>R        \ n1 n2 -- ; move two cells to return stack
2R>        \ -- n1 n2 ; move two cells from return stack
2R@        \ -- n1 n2 ; copy two cells from return stack
R'@        \ -- n ; copy second item from return stack
```

Input helpers:

```forth
REFORTH    \ return to interpreter for input inside a definition
$IN        \ prompt for counted string
#IN        \ prompt for number
CHAR       \ parse next character and return ASCII value
S"         \ place string in PAD
```

String and block helpers:

```forth
STRING     \ n -- ; create string variable of length n
PLACE      \ addr n dest -- ; move counted string
+PLACE     \ addr n dest -- ; append counted string
BLK>PAD    \ blk padblk -- ; copy block to PAD
PAD>BLK    \ blk padblk -- ; copy PAD to block
DUMP       \ addr n -- ; formatted memory dump
UNTHREAD   \ "word" -- ; decompile a Forth word
VOC?       \ -- ; print CURRENT and CONTEXT vocabulary IDs
WORDS      \ -- ; list words in current vocabulary
```

Case construct:

```forth
: TEST
   CASE
      5 OF ." 5" ENDOF
      9 OF ." 9" ENDOF
   ENDCASE ;
```

Recursion helper:

```forth
: FACTORIAL
   DUP 1- DUP 2 > IF MYSELF THEN * ;
```

User stack words:

```forth
PUSH       \ n --
POP        \ -- n
2PUSH      \ d --
2POP       \ -- d
UCLEAR     \ clear user stack
GET[]      \ n -- value
PUT[]      \ value n --
2GET[]     \ n -- d
2PUT[]     \ d n --
U@         \ -- n ; top user-stack value
U'@        \ -- n ; second user-stack value
2U@        \ -- d ; top double value
2U'@       \ -- d ; second double value
```

Virtual block-backed matrices:

```forth
V2MATRIX   \ r c strtblk -- ; create matrix of doubles in block memory
VMATRIX    \ r c strtblk -- ; create virtual matrix, one-based index
VCMATRIX   \ r c strtblk -- ; create virtual character matrix
```

---

## 15. System Notes

Important `+ORIGIN` offsets:

```forth
8  +ORIGIN    \ FIG release number
9  +ORIGIN    \ FIG revision number
10 +ORIGIN    \ user's version
12 +ORIGIN    \ last NFA, top word in FORTH vocabulary
14 +ORIGIN    \ backspace character used by EXPECT
16 +ORIGIN    \ base of user's memory, initial UP
18 +ORIGIN    \ S0
20 +ORIGIN    \ R0
22 +ORIGIN    \ TIB
24 +ORIGIN    \ WIDTH
26 +ORIGIN    \ WARNING
28 +ORIGIN    \ FENCE
30 +ORIGIN    \ DP
32 +ORIGIN    \ VOC-LINK
```

User variable offsets:

```forth
6    S0          \ parameter stack base
8    R0          \ return stack base
10   TIB         \ terminal input buffer address
12   WIDTH       \ maximum word-name length
14   WARNING     \ error handling: 0=numbers, 1=strings, -1=abort
16   FENCE       \ protected dictionary area
18   DP          \ top of dictionary
20   VOC-LINK    \ vocabulary link pointer
22   @KEY        \ CFA for character input
24   @EMIT       \ CFA for character output
26   @BLKRD      \ CFA for block input
28   @BLKWRT     \ CFA for block output
30   BLK         \ current block
32   IN          \ current input-stream character offset
34   OUT         \ output character count
36   SCR         \ current screen
38   OFFSET      \ lowest block number to use
40   CONTEXT     \ vocabulary used for execution/search
42   CURRENT     \ vocabulary used for definitions
44   STATE       \ interpreter/compiler state
46   BASE        \ numeric base
48   DPL         \ decimal point locator
52   CSP         \ temporary storage for stack pointer
54   #R          \ editor cursor offset
56   HLD         \ pictured numeric output pointer
58   @CR         \ CFA for newline
60   MODE        \ assembler workspace
62   @PAUSE      \ CFA for cooperative multitasking primitive
```

8086 register use:

```text
FORTH role       8086 register
---------        -------------
IP               SI
W                DX
SP               SP
RP               BP
AX               general purpose
```

Other registers are generally available to code words.

---

## 16. Practical Working Pattern

A typical edit-test-save cycle is:

```forth
DOS-BLOCKS       \ or FORTH-BLOCKS
n LIST           \ inspect block
n LOAD           \ load source
n ED             \ edit source, if full-screen editor is loaded
UPDATE
FLUSH
SAVE-FORTH       \ DOS-hosted system only
```

For standalone use, copy the image through the RAM/block tools and write it back using the standalone disk mechanism.
