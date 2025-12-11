import random


class BatchGenerator:
    """Yield batches of aligned sequences; optional shuffle by indices."""

    def __init__(self, list_of_sequences, batch_size, shuffle=False):
        if batch_size <= 0:
            raise ValueError("batch_size must be positive")
        self.list_of_sequences = list_of_sequences
        self.batch_size = batch_size
        self.shuffle = shuffle
        self._length = self._validate_and_len()

    def _validate_and_len(self):
        if not self.list_of_sequences:
            return 0
        first_len = len(self.list_of_sequences[0])
        for seq in self.list_of_sequences[1:]:
            if len(seq) != first_len:
                raise ValueError("All sequences must have the same length")
        return first_len

    def __iter__(self):
        if self._length == 0:
            return iter(())
        idx = list(range(self._length))
        if self.shuffle:
            random.shuffle(idx)
        step = self.batch_size
        for left in range(0, self._length, step):
            take = idx[left:left + step]
            yield [[seq[i] for i in take] for seq in self.list_of_sequences]
