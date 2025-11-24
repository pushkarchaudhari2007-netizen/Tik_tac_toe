Start
 |
 v
Initialize 3x3 Board  --->  Set current_player = 'X'
 |
 v
Loop until game ends
 |
 v
Display Board
 |
 v
Ask player to input Row (0-2) and Column (0-2)
 |
 v
Validate Input?
 |----------------------No-------------------------|
 |                                              Print "Invalid / Out of range" message
 |                                              Go back for new input
 v
Check if cell is empty?
 |----------------------No-------------------------|
 |                                              Print "Cell already taken"
 |                                              Go back for new input
 v
Place mark (X or O) on board
 |
 v
Check Winner?
 |----------------------Yes------------------------|
 |                                              Display board
 |                                              Announce "Player X/O Wins"
 |                                              End Game
 v
Check Board Full?
 |----------------------Yes------------------------|
 |                                              Display board
 |                                              Print "It's a Draw!"
 |                                              End Game
 v
Switch Player (X -> O or O -> X)
 |
 v
Repeat Loop
