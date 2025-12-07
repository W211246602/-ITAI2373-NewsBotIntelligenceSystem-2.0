def simple_topic_table(d):
    return '\n'.join([f"Topic {k}: {', '.join(v)}" for k,v in d.items()])
