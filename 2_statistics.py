import statistics
nums = [4, 8, 11, 10, 6]


def get_statistics(numbers) -> dict:
    return {'sum': sum(numbers), 'avg': round(statistics.mean(numbers), 2),
            'min': min(numbers), 'max': max(numbers), 'length': len(numbers)}


print(get_statistics(nums))
