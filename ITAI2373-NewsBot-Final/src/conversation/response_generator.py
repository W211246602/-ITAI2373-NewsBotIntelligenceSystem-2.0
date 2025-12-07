class ResponseGenerator:
    def format_analysis(self, analysis):
        parts=[]
        if 'summary' in analysis:
            parts.append('Summary:\n'+analysis['summary'])
        if 'classification' in analysis:
            parts.append('Labels: '+str(analysis['classification']))
        return '\n\n'.join(parts)
