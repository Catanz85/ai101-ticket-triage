from numbers import Integral

from vectors import build_vocabulary, bag_of_words, cosine


class NearestNeighborClassifier:
    def __init__(self, training_tickets):
        self.training_tickets = list(training_tickets)

        self.vocab = build_vocabulary(
            [ticket["text"] for ticket in self.training_tickets]
        )

        self.training_vectors = [
            bag_of_words(ticket["text"], self.vocab)
            for ticket in self.training_tickets
        ]

    def _rank_neighbors(self, text, exclude_id=None):
        query_vector = bag_of_words(text, self.vocab)
        neighbors = []

        for ticket, vector in zip(
            self.training_tickets,
            self.training_vectors
        ):
            if exclude_id is not None and ticket["id"] == exclude_id:
                continue

            similarity = cosine(query_vector, vector)

            neighbors.append({
                "id": ticket["id"],
                "text": ticket["text"],
                "category": ticket["category"],
                "similarity": float(similarity)
            })

        neighbors.sort(
            key=lambda item: (-item["similarity"], item["id"])
        )

        return neighbors

    def _validate_k(self, k, eligible_count):
        if isinstance(k, bool) or not isinstance(k, Integral):
            raise TypeError("k must be an integer")

        if k < 1 or k > eligible_count:
            raise ValueError(
                f"k must be between 1 and {eligible_count}"
            )

    def trace(self, text, k=1, *, exclude_id=None):
        ranked = self._rank_neighbors(text, exclude_id)
        self._validate_k(k, len(ranked))

        selected = ranked[:k]
        votes = {}

        for neighbor in selected:
            category = neighbor["category"]
            votes[category] = votes.get(category, 0) + 1

        winning_votes = max(votes.values())

        leaders = {
            category
            for category, count in votes.items()
            if count == winning_votes
        }

        # Resolve ties using the nearest leading category.
        prediction = next(
            neighbor["category"]
            for neighbor in selected
            if neighbor["category"] in leaders
        )

        return {
            "prediction": prediction,
            "k": int(k),
            "neighbors": selected,
            "votes": votes,
            "vote_share": winning_votes / k,
            "tie_break_used": len(leaders) > 1,
            "all_zero_similarity": all(
                neighbor["similarity"] == 0.0
                for neighbor in ranked
            ),
            "excluded_id": exclude_id
        }

    def predict(self, text, k=1, *, exclude_id=None):
        return self.trace(
            text,
            k,
            exclude_id=exclude_id
        )["prediction"]


DEMO_TICKETS = (
    "I was charged twice for my monthly water bill.",
    "I cannot log into my account to update my mailing address.",
    "The online service request form displays an error when I submit it.",
)


def main():
    from tickets import load_tickets

    training = load_tickets("train")
    classifier = NearestNeighborClassifier(training)

    print("Nearest-neighbor ticket classification")
    print(f"Training tickets: {len(training)}")
    print(f"Training vocabulary: {len(classifier.vocab)}")
    print("Vote share is not correctness probability.")

    for index, text in enumerate(DEMO_TICKETS, start=1):
        print()
        print(f"DEMO-{index:03d}: {text}")

        for k in (1, 5):
            trace = classifier.trace(text, k)

            print(f"  k={k}")
            print(f"  Prediction: {trace['prediction']}")
            print(f"  Votes: {trace['votes']}")
            print(f"  Vote share: {trace['vote_share']:.0%}")
            print(f"  Tie break: {trace['tie_break_used']}")

            if trace["all_zero_similarity"]:
                print("  Warning: no nonzero similarity evidence")

            if index <= 2:
                print("  Nearest training tickets:")

                for rank, neighbor in enumerate(
                    trace["neighbors"], start=1
                ):
                    print(
                        f"    {rank}. ID={neighbor['id']} | "
                        f"category={neighbor['category']} | "
                        f"similarity={neighbor['similarity']:.6f}"
                    )
                    print(f"       {neighbor['text']}")


if __name__ == "__main__":
    main()
