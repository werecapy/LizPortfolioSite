# CSS and Your Epub Fiber Arts Patterns
So, what is CSS and why do I need it for my fiber arts pattern? Cascading Style Sheets (CSS) is a script that tells a computer how a document should look. Things like font, text size, color, and more can be controlled in the document. 


```/* Keep chart images within the page */
img {
  max-width: 100%;
  height: auto;
}

/* Row instructions */
p {
  margin: 0 0 0.6em 0;
  line-height: 1.4;
}

/* Bold row labels stay on the same line as text */
strong {
  font-weight: bold;
}

/* Keep headings with the content that follows */
h1, h2, h3 {
  page-break-after: avoid;
}

/* Callout for notes and tips */
blockquote {
  margin: 1em 0;
  padding: 0.5em 1em;
  border-left: 3px solid #999;
}

/* Avoid awkward splitting of tables */
table {
  width: 100%;
  border-collapse: collapse;
}
tr {
  page-break-inside: avoid;
}
```