import React from 'react';

function CitationHighlighter({ text, citations }) {
  if (!citations.length) {
    return <div className="no-citations">No citations found</div>;
  }

  const renderHighlightedText = () => {
    let lastIndex = 0;
    const elements = [];

    citations.sort((a, b) => a.start_pos - b.start_pos);

    citations.forEach((citation, index) => {
      // Text before citation
      if (lastIndex < citation.start_pos) {
        elements.push(
          <span key={`text-${index}`}>
            {text.substring(lastIndex, citation.start_pos)}
          </span>
        );
      }

      // Highlighted citation
      const className = citation.valid ? 'citation-valid' : 'citation-invalid';
      elements.push(
        <span key={`citation-${index}`} className={`highlight ${className}`} title={citation.suggestion || 'Valid citation'}>
          {text.substring(citation.start_pos, citation.end_pos)}
        </span>
      );

      lastIndex = citation.end_pos;
    });

    // Remaining text
    if (lastIndex < text.length) {
      elements.push(
        <span key="text-end">
          {text.substring(lastIndex)}
        </span>
      );
    }

    return elements;
  };

  return (
    <div className="citation-highlighter">
      <h3>📌 Highlighted Citations</h3>
      <div className="highlighted-text">
        {renderHighlightedText()}
      </div>
      <div className="legend">
        <span><span className="highlight citation-valid"></span> Valid Citation</span>
        <span><span className="highlight citation-invalid"></span> Invalid / Needs Review</span>
      </div>
    </div>
  );
}

export default CitationHighlighter;