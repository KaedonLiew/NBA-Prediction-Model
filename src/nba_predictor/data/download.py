"""
This file is to download NBA seasons bit by bit as opposed to submitting one big request for all seasons to prevent 
time outs to the API, additionally we do not want all of NBA history anyways since the game is very different now compared
to the 90s
"""

from nba_api.stats.endpoints import leaguegamefinder

def make_seasons(year_start, year_end):
    """
    Creates a list of strings in yearly intervals to match what the NBA API requires to call seasons

    Args:
        year_start: Start of season year (int)
        year_end: End of season year (int)

    Return: 
        Yearly interval between seasons from start to end
    
    Example:
        Args = 2015, 2020
        Return = ['2015-16',....,'2019-20']
        """
    season_list = []

    for i in range(year_start, year_end):
        end = str(i + 1)[2:]
        season_list.append(f"{i}-{end}")

    return season_list

def fetch_season(season):
    """
    Download all regular season games for one season, e.g. '2024-25'.

    Args:
        season: Singular year season e.g. '2024-25' 

    Returns:
        A DataFrame for a single season."""
    pass

def fetch_all_seasons(seasons):
    """
    Loops fetch_season function and compiles them to output one DataFrame for the seasons the user calls

    Arg:
        seasons: List of yearly season intervals from make_seasons function  

    Returns:
        One singular compiled DataFrame for all seasons for user's input
    """
    pass

def save_raw(df, path):
    """
    This function write the file for the NBA seasons

    Args:
        df: DataFrame of all NBA seasons
        path: file to write the data to
    
    Returns:
        None
    """

def main():
    year_start = input("Enter start of season year")
    year_end = input("Enter end of season year")

    seasons = make_seasons(year_start, year_end)
    df_seasons = fetch_all_seasons(seasons)
    save_raw(df_seasons, path)

if __name__ == "__main__":
    main()

