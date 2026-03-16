import os 
from psl import PSL 
 
# ── Helper ────────────────────────────────────────────────── 
def print_banner(): 
    print('=' * 55) 
    print('   PSL SEASON 10 MANAGEMENT SYSTEM  |  Python OOP') 
    print('=' * 55) 
 
# ── Main Menu ──────────────────────────────────────────────── 
def main(): 
    league = PSL('Season 10', 2025) 
 
    # Load data from files (relative paths from project root) 
    league.load_franchises('data/teams.txt')
    league.load_venues('data/venues.txt') 
    league.load_players('data/players.txt') 
    league.load_coaching_staff('data/coaching_staff.txt') 
    league.generate_schedule() 
 
    print_banner() 
    while True: 
        print('\n  1. View All Franchises & Squads') 
        print('  2. View All Venues') 
        print('  3. Run Full Season Simulation') 
        print('  4. Display Points Table') 
        print('  5. Show Top Scorer & Top Wicket-Taker') 
        print('  0. Exit') 
        choice = input('\n  Enter choice: ').strip() 
 
        if   choice == '1': league.display_all_franchises() 
        elif choice == '2': league.display_all_venues() 
        elif choice == '3': league.run_season() 
        elif choice == '4': league.display_points_table() 
        elif choice == '5': 
            print(f'Top Scorer:        {league.find_top_scorer()}') 
            print(f'Top Wicket-Taker:  {league.find_top_wicket_taker()}') 
        elif choice == '0': 
            print('Goodbye! Pakistan Zindabad!') 
            break 
        else: 
            print('Invalid choice. Try again.') 

if __name__ == '__main__': 
    main()  