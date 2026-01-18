import pandas as pd


def get_stat(df, columns, cum_proportion=False, empty_label="empty"):
    x = df[columns].fillna(empty_label)
    stat = pd.concat(
        [
            x.value_counts().rename("count"),
            x.value_counts(normalize=True).rename("proportion"),
        ],
        axis=1,
    ).sort_values("count", ascending=False)

    if cum_proportion:
        stat["cum_proportion"] = stat["proportion"].cumsum()
    return stat


def get_link(prep_id, message_id):
    return f"https://eruditor-group.org/admin/c/spb.mstr/preps.php?id={prep_id}&fmid={message_id}"


def process_in_chunks(chunk_size=2000):
    """
    Декоратор для обработки данных по чанкам.
    """

    def decorator(func):
        def wrapper(data, *args, **kwargs):
            result_df = pd.DataFrame()
            for i in tqdm(
                range(0, len(data), chunk_size),
                desc=f"Processing {func.__name__} chunks",
            ):
                chunk = data[i : i + chunk_size]
                try:
                    chunk_df = func(chunk, *args, **kwargs)
                    result_df = pd.concat([result_df, chunk_df], ignore_index=True)
                except Exception as e:
                    print(f"Error processing chunk {i // chunk_size}: {e}")
            return result_df

        return wrapper

    return decorator
