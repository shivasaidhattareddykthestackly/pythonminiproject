# Mini Project 8: Voting System


votes = {}

def add_candidate(name):
    if name not in votes:
        votes[name] = 0


def add_vote(candidate):
    if candidate in votes:
        votes[candidate] += 1
    else:
        raise ValueError('Candidate not found')


def display_winner():
    if not votes:
        return None
    winner = max(votes.items(), key=lambda item: item[1])
    return winner


def main():
    add_candidate('Alice')
    add_candidate('Bob')
    add_vote('Alice')
    add_vote('Bob')
    add_vote('Alice')
    print('Vote counts:', votes)
    winner, count = display_winner()
    print(f'Winner: {winner} with {count} votes')


if __name__ == '__main__':
    main()
