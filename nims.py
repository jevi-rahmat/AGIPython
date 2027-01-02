# Rahmat Jevi
# 2.6
# Dec 31, 2026
# nims.py
from docutils.parsers import null


def play_nims(pile, max_stones):
    '''
    An interactive two-person game; also known as Stones.
    @param pile: the number of stones in the pile to start
    @param max_stones: the maximum number of stones you can take on one turn
    '''

    ## Basic structure of program (feel free to alter as you please):

#    while [pile is not empty]:
#        while [player 1's answer is not valid]:
#            [ask player 1]
#            [execute player 1's move]
#
#        while [player 2's answer is not valid]:
#            [ask player 2]
#            [execute player 2's move]
#
#    print "Game over"

    while pile > 0:

        player_one_turn = False
        player_two_turn = False

        # Player 1's turn
        while player_one_turn == False:
            player_one_input = int(input("P1 | Pick a number between 1 to " + str(max_stones) + ": "))

            if 1 <= player_one_input <= max_stones:
                pile = pile - player_one_input
                player_one_turn = True

                if pile < 0:
                    print("Player 1 wins!")
                    break
            else:
                print("P1 | Input not allowed, try again!")

        # Player 2's turn
        while player_two_turn == False:
            player_two_input = int(input("P2 | Pick a number between 1 to " + str(max_stones) + ": "))

            if 1 <= player_two_input <= max_stones:
                pile = pile - player_two_input
                player_two_turn = True

                if pile < 0:
                    print("Player 2 wins!")
                    break
            else:
                print("P2 | Input not allowed, try again!")


pile = 20
max_stones = 5
play_nims(pile, max_stones)