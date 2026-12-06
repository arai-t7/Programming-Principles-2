
from db import (
    get_or_create_player,
    save_result,
    get_personal_best,
    get_top_scores
)

username = "Arai"

try:
    player_id = get_or_create_player(username)
    print("Player created! ID:", player_id)

    save_result(username, 100, 2)
    print("Score saved!")

    best = get_personal_best(username)
    print("Personal Best:", best)

    scores = get_top_scores()
    print("Leaderboard:", scores)

except Exception as e:
    print("Error:", e)
