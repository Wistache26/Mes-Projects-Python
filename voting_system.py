def project_24_voting_system():
    """Simple voting/polling system"""
    candidates = {}
    votes = {}
    voters = set()

    print("=== Voting System ===")

    # Setup candidates
    num_candidates = int(input("How many candidates? "))
    for i in range(num_candidates):
        name = input(f"Enter candidate {i+1} name: ")
        candidates[name] = 0

    # Voting process
    while True:
        print("\n=== Cast Your Vote ===")
        voter_id = input("Enter your voter ID (or 'results' to end): ")

        if voter_id == "results":
            break

        if voter_id in voters:
            print("You have already voted!")
            continue

        print("\nCandidates:")
        for i, name in enumerate(candidates.keys(), 1):
            print(f"{i}. {name}")

        choice = int(input("Enter candidate number: "))
        candidate_list = list(candidates.keys())

        if 1 <= choice <= len(candidate_list):
            selected = candidate_list[choice - 1]
            candidates[selected] +=1
            voters.add(voter_id)
            print(f"✓ Vote recorded for {selected}")
        else:
            print("Invalid choice!")

    # Display results
    print("\n=== RESULTS ===")
    total_votes = sum(candidates.values())
    print(f"Total votes: {total_votes}")

    for candidate, votes in sorted(candidates.items(), key=lambda x: x[1], reverse=True):
        print(f"{candidates}: {votes} votes")
project_24_voting_system()