import json
from collections import Counter


class Tokenizer:
    SPECIAL_TOKENS = {
        "<PAD>": 256,
        "<UNK>": 257,
        "<BOS>": 258,
        "<EOS>": 259,
    }

    def __init__(self):
        self.vocab = {
            i: bytes([i]) for i in range(256)
        }

        for token, idx in self.SPECIAL_TOKENS.items():
            self.vocab[idx] = token

        self.merges = []
        self.merge_ranks = {}
        self.next_id = 260

    def train(self, texts, vocab_size=1000, min_frequency=2):

        sequences = [
            list(text.encode("utf-8"))
            for text in texts
        ]

        while self.next_id < vocab_size:
            pairs = Counter()

            for sequence in sequences:
                for i in range(len(sequence) - 1):
                    pairs[(sequence[i], sequence[i + 1])] += 1

            if not pairs:
                break

            best_pair, frequency = min(
                pairs.items(),
                key=lambda item: (-item[1], item[0])
            )

            if frequency < min_frequency:
                break

            left, right = best_pair
            new_id = self.next_id

            self.vocab[new_id] = (
                self.vocab[left] + self.vocab[right]
            )

            self.merges.append((left, right, new_id))
            self.merge_ranks[(left, right)] = new_id

            new_sequences = []

            for sequence in sequences:
                merged = []
                i = 0

                while i < len(sequence):
                    if (
                        i + 1 < len(sequence)
                        and (sequence[i], sequence[i + 1]) == best_pair
                    ):
                        merged.append(new_id)
                        i += 2
                    else:
                        merged.append(sequence[i])
                        i += 1

                new_sequences.append(merged)

            sequences = new_sequences
            self.next_id += 1

        return self

    def _encode_bytes(self, data):
        tokens = list(data)

        for left, right, new_id in self.merges:
            merged = []
            i = 0

            while i < len(tokens):
                if (
                    i + 1 < len(tokens)
                    and tokens[i] == left
                    and tokens[i + 1] == right
                ):
                    merged.append(new_id)
                    i += 2
                else:
                    merged.append(tokens[i])
                    i += 1

            tokens = merged

        return tokens

    def encode(self, text, add_special_tokens=True):
        ids = []

        if add_special_tokens:
            ids.append(self.SPECIAL_TOKENS["<BOS>"])

        specials = sorted(
            self.SPECIAL_TOKENS,
            key=len,
            reverse=True
        )

        segments = []
        current = ""
        i = 0

        while i < len(text):
            matched = None

            for special in specials:
                if text.startswith(special, i):
                    matched = special
                    break

            if matched:
                if current:
                    segments.append(current)
                    current = ""

                segments.append(matched)
                i += len(matched)
            else:
                current += text[i]
                i += 1

        if current:
            segments.append(current)

        for segment in segments:
            if segment in self.SPECIAL_TOKENS:
                ids.append(self.SPECIAL_TOKENS[segment])
            else:
                ids.extend(
                    self._encode_bytes(
                        segment.encode("utf-8")
                    )
                )

        if add_special_tokens:
            ids.append(self.SPECIAL_TOKENS["<EOS>"])

        return ids

    def decode(self, ids, skip_special_tokens=True):
        result = bytearray()

        for idx in ids:
            if idx in self.SPECIAL_TOKENS.values():
                if skip_special_tokens:
                    continue

                token = next(
                    name for name, value
                    in self.SPECIAL_TOKENS.items()
                    if value == idx
                )
                result.extend(token.encode("utf-8"))
            elif idx in self.vocab:
                result.extend(self.vocab[idx])
            else:
                raise ValueError(f"Token ID inconnu : {idx}")

        return result.decode("utf-8", errors="replace")

    def tokenize(self, text):
        import re

        pattern = r"\w+|[^\w\s]"
        return re.findall(pattern, text, flags=re.UNICODE)

    def save(self, path="tokenizer.json"):
        data = {
            "version": 1,
            "vocab": {
                str(idx): (
                    value.hex()
                    if isinstance(value, bytes)
                    else {"special": value}
                )
                for idx, value in self.vocab.items()
            },
            "merges": self.merges,
            "next_id": self.next_id,
        }

        with open(path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=2, ensure_ascii=False)

    def load(self, path="pirates_tokenizer.json"):
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)

        if data.get("version") != 1:
            raise ValueError("Version de tokenizer incompatible.")

        self.vocab = {}

        for idx, value in data["vocab"].items():
            if isinstance(value, dict):
                self.vocab[int(idx)] = value["special"]
            else:
                self.vocab[int(idx)] = bytes.fromhex(value)

        self.merges = [
            tuple(merge) for merge in data["merges"]
        ]

        self.merge_ranks = {
            (left, right): new_id
            for left, right, new_id in self.merges
        }

        self.next_id = data["next_id"]

        return self

    @property
    def vocab_size(self):
        return len(self.vocab)
