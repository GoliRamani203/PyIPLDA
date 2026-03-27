import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# --- STEP 1: LOAD DATA ---
# Ensure these files are in the same folder as this script
matches = pd.read_csv('matches.csv')
deliveries = pd.read_csv('deliveries.csv')

def run_analysis():
    print("Starting PyIPLDA Analysis...\n")

    # --- STEP 2: TOSS IMPACT ANALYSIS ---
    # Does winning the toss lead to winning the match?
    toss_match_win = matches['toss_winner'] == matches['winner']
    win_counts = toss_match_win.value_counts()
    
    plt.figure(figsize=(6,6))
    plt.pie(win_counts, labels=['Toss Winner Won', 'Toss Winner Lost'], autopct='%1.1f%%', startangle=140)
    plt.title('Impact of Winning the Toss')
    plt.show()

    # --- STEP 3: TOP 10 PLAYERS (Match Awards) ---
    top_players = matches['player_of_match'].value_counts()[:10]
    plt.figure(figsize=(10,5))
    sns.barplot(x=top_players.index, y=top_players.values, palette='magma')
    plt.title('Top 10 Player of the Match Winners')
    plt.xticks(rotation=45)
    plt.show()

    # --- STEP 4: BATSMAN STATS (Ball-by-Ball) ---
    # We will look at Virat Kohli as an example
    player_name = 'V Kohli'
    player_data = deliveries[deliveries['batsman'] == player_name]
    
    total_runs = player_data['batsman_runs'].sum()
    total_balls = player_data.shape[0]
    strike_rate = (total_runs / total_balls) * 100

    print(f"--- Statistics for {player_name} ---")
    print(f"Total Runs: {total_runs}")
    print(f"Strike Rate: {strike_rate:.2f}")
    print(f"Balls Faced: {total_balls}\n")

if __name__ == "__main__":
    run_analysis()