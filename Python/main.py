from HorseSearch import HorseSearch, HorseWinSearch
from TotalLists import TotalEarnings, TotalWins, HorseAge
from HorseComparisons import HorseRivalry, JockeyHorses, HorseWinrate

def main():
# Menu
# 1. Horse Search (Shows all the races)
# 2. Horse Win Search (shows only the races that a horse won and the earnings, only for one horse)
# 3. Shows total earnings for all horses. 
# 4. Show Win list for all horses grouped by Horse Name and Grade ordered by Name and Grade (shows all horses in a list). 
# 5. Search horse and shows the other horses they competed with
# 6. Show which horses each jocky rode one in races.
# 7. show Avrage horse winrate. 
# 8. Show age of each horse Grouped by Alive and dead, ordered by oldest to youngest
    selection = input("Select option\n " \
    "Menu\n" \
    "1. Show all races for a horse.\n" \
    "2. Shows all races won for a horse.\n" \
    "3. Shows total earnings for all horses. \n" \
    "4. Show Win list for all horses.\n" \
    "5. Show race rivalry for a given horse.\n" \
    "6. Show which horses each jockey rode on\n" \
    "7. show  the avrage winrate the horses. \n" \
    "8. Show age of each horse.\n" \
    "Input: ")

    match int(selection):
        case 1:
            HorseSearch()
        case 2:
            HorseWinSearch()
        case 3:
            TotalEarnings()
        case 4:
            TotalWins()
        case 5:
            HorseRivalry()
        case 6:
            JockeyHorses()
        case 7:
            HorseWinrate()
        case 8:
            HorseAge()
        case _:
            return

if __name__ == '__main__':
    main()






