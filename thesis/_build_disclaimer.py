#!/usr/bin/env python3
"""The Disclaimer on the Use of Machines: a SEPARATE WORK, not a part of the
dissertation.

It has its own title, its own identifiers and its own citation count. That is
why it lives in its own module and why its landing page carries its own
Highwire tags: the rule that sub-pages carry none applies to parts of one work,
and this is not one of those. /thesis/propositions/ is a part of Orthopraxy.
/thesis/disclaimer/ is a different record that points at Orthopraxy.

The prose below is the only copy. The landing page and the deposited PDF are
both generated from it, so the document a reader downloads and the page a
crawler reads cannot say different things. Do not hand-edit either output.

Imported by _build.py so that one build command, one --check and one sitemap
cover both works.
"""
import html, re

W = {
    "title":      "Disclaimer on the Use of Machines",
    "author":     "Pissarro, Paul-Alexander Arthur",
    "orcid":      "0009-0000-0830-8438",
    "publisher":  "Church of Conceptual Art",
    "year":       "2026",
    "version":    "v1",
    "draft":      "v0.4, 9 December 2026",
    # Minted by Knowledge Commons at deposit. Both stay None until then, and the
    # page says so rather than showing a blank. Fill them from the deposit, not
    # from memory, and rebuild.
    "doi_concept": "10.17613/xw8e6-t9c81",
    "doi":         "10.17613/sm9er-kzy08",
    # The work this supplements. Concept DOI, never a version DOI: a version DOI
    # would pin the link to v0.2 and leave it pointing at a superseded document.
    "parent_doi":  "10.17613/2apwd-an524",
    "parent_url":  "https://paulpissarro.com/thesis/",
    "parent_title": "The Dissertation as Orthopraxy: Examination, Citation, and the Legal Form of Access",
    "pdf":        "https://paulpissarro.com/thesis/pissarro-2026-disclaimer-machines-v1.pdf",
    "base":       "https://paulpissarro.com",
    "licence":    "CC BY 4.0 International",
    "licence_url": "https://creativecommons.org/licenses/by/4.0/",
    # False until it is deposited and has a DOI. A page that asks to be indexed
    # before it has an identifier is asking a crawler to record a work with no
    # address. Flip it in the same edit that fills the DOIs.
    "indexable":  True,
    "deposited":  "2026-12-11",
}

ABSTRACT = (
    "An account of how this dissertation was produced, and of what follows from the method "
    "for the argument it makes. The author holds no graduate credential and the work has been "
    "heavily assisted by a large language model throughout. A dissertation arguing that an "
    "institution certifies something other than what it claims cannot conceal its own production "
    "without refuting itself, so the method is declared rather than omitted, with a partial record "
    "of the errors it produced and where each correction can be inspected."
)

KEYWORDS = ["disclosure", "research method", "artificial intelligence",
            "scholarly communication", "citation", "independent scholarship"]

# Block forms: a plain string is a paragraph. ("b", lead, rest) is a paragraph
# with a bold opening. ("q", text, note) is the registry quotation.
SECTIONS = [
 (1, "The author's position", [
  "The author holds no graduate or postgraduate academic credential. His formal education ended with a secondary school diploma from Horace Mann School in New York. He was not trained in academic research and has been learning what the process involves while doing it.",
  "One form of access was available to him, and it is stated here rather than left out. Much of his close circle holds postgraduate or doctoral qualifications, and the two readers who cleared the abstract before deposit came from it.",
  "This work argues that entry to the scholarly record is gated on the legal form of the depositor rather than on the quality of the work. To make that argument while hiding the access its own author had would be dishonest. The claim is not that he lacked advantages. It is that the gate under examination, institutional affiliation, is not one of them, and that the gate measures something other than merit.",
 ]),
 (2, "What was used, and what it was used on", [
  "The temptation in a disclosure like this is to soften it. The accurate description is a co-pilot credit.",
  "A large language model assisted every part of this process: research, ideation, cross-referencing, finding and retrieving primary sources, drafting and redrafting, the scripts that generate the deposited documents and the web pages, and step-by-step guidance through deposit procedures the author had never performed. This document was produced the same way. The author's practice is to speak to the model as he would to a writing partner from a different species.",
  "That is the method. It is not the authorship.",
  "The direction and the specifics are the author's and he takes full responsibility for both. The thesis is his. So are the decisions: to constitute an institution rather than petition one, to open a citation ledger empty and dated before any deposit existed, to deposit the abstract alone rather than the whole apparatus, and to keep the work's identifier once the cost of moving it was understood. Where a structural idea was reached jointly, as the register architecture was, this document says so.",
  "What follows from the concept is a marriage of that concept and the capabilities of machine learning. Neither half produces this work alone. The model has no stake in whether the dissertation exists and originates nothing. The author could not have worked at this pace, or across this many unfamiliar fields, without it.",
  "Separate from authorship, and running throughout, is the author's contribution to the method itself: diligence and common sense applied to everything the model returns.",
 ]),
 (3, "Why the disclosure is structural rather than procedural", [
  "This dissertation argues that an institution certifies something other than what it claims to certify, and that the ceremony performing the certification is what conceals the gap. A dissertation making that argument while concealing its own production would refute itself on every page. That claim is held at C15 and shown working at each pillar in section 8.",
  "The Induction works the same way. It states its method plainly before performing it, on the finding that disclosure accompanied by a rationale does not remove the effect. This section applies that move to production rather than to rhetoric. It is declared, and the work stands or falls afterward.",
  "The commitment to write it was on the record before the document existed. The artificial intelligence disclosure field of the deposited record, published 19 November 2026, states that a full account of the method is being prepared as a separate deposit. That sentence is public, dated, and predates everything below it.",
 ]),
 (4, "The failure mode, named precisely", [
  "The model's characteristic failure here has not been fabrication, though that happened too. It has been assuming its own perspective was correct, with fluency and confidence. Catching those errors has been the author's standing job alongside the work itself.",
  "This is a recognisably human condition, which is the interesting part.",
  "What follows is a partial record, limited to errors that affected the argument. Each entry says where the correction can be inspected. Entries marked as visible in the registry can be checked by any reader against the published propositions. Entries marked as held in the working papers rest on the project's internal record, and are included because a list of only the conveniently documented errors would not be a disclosure.",
  ("b", "A citation to a source that does not support it.",
   "A claim was attributed to Hull 1933 at a page supporting nothing of the kind, and no source anywhere makes that citation. The model had reconstructed a plausible reference rather than retrieved one. <i>Held in the working papers.</i>"),
  ("b", "Characterisations attributed to the wrong scholar.",
   "Two propositions credited Hull with findings and phrasing belonging to Kirsch. A third credited him with a conclusion about the induction's contribution that he never stated. What Hull actually reported is now held separately as a historical claim. <i>Visible at B1, B2 and A13.</i>"),
  ("b", "An empirical claim stated more strongly than the evidence.",
   "A proposition asserted that disclosure does not remove a procedure's efficacy. The real finding is narrower: bare disclosure produces no effect, and the rationale accompanying it is the active ingredient. The overstatement was introduced, corrected, then reintroduced weeks later by a second model drafting independently. <i>Visible at B5 and C9.</i>"),
  ("b", "An objection mistaken for an ally.",
   "Graham Wagstaff was grouped with the non-state tradition and read as supporting the argument. He is a leading figure in that tradition, and both halves of the reading were wrong. He argues that an altered state should be central to any definition of hypnosis, which contradicts the subtraction test directly. His non-state position is a compliance position rather than a co-creation one, which cuts against the attribution account the work goes on to build. He now stands in the registry as an objection rather than a source. <i>Visible at B19, with three of his works in the references.</i>"),
  ("b", "An inverted reading of the evidence.",
   "The model spent a day treating the presence of contribution language in doctoral regulations as damage to the thesis, and built corrections around that reading. Shown the result, the author asked whether it did not hand him the argument outright. It did. Regulations committing institutions in writing to certify contribution are the evidence, not the obstacle. The model had inverted the polarity of the whole finding while verifying each component of it scrupulously. <i>Held in the working papers; the material enters the record with Part I.</i>"),
  ("b", "A search returning nothing, reported as absence.",
   "The model queried a search tool that had already failed repeatedly in the same session, received nothing, and reported that the work was not indexed. It was indexed, as the first four results. An argument was then built on the false premise, casting doubt on a real result. <i>Held in the working papers.</i>"),
  "The author identified the inverted reading and the reported absence. The rest surfaced during verification. The pattern across all of them is that verification was performed on the parts and not on the frame.",
 ]),
 (5, "What follows: reception has changed shape", [
  "This work argues that scholarship registers contribution through citation, that examination necessarily comes before citation, and that the doctorate therefore certifies a forecast.",
  "That premise is now under pressure from the other direction.",
  "In November 2026, a search for this work's title returned an automatically generated summary of its argument, accurate in substance, assembled from the deposited record and the landing page. It described the forecast argument, the guild inheritance, the Humboldt memorandum and its publication ninety-three years later, the gating of indexes on legal form, and the proposed separation of quality assurance from the registration of contribution.",
  "The deposited record showed 194 views and 162 downloads on 20 November 2026, and 212 views and 185 downloads five days later. Of the later figure, 34 views and 41 downloads belonged to v0.2, deposited on 19 November. More downloads than views means arrivals that reached the file without passing the record page at all.",
  "Nothing here claims the behaviour observed will continue. Automatically generated summaries move, and a reader coming to this document later should expect something different or nothing at all. What is recorded is what the field did on the days it was looked at. That is a fact about those days and is offered as nothing more.",
  "The summary is not a citation. It accrues nothing to this work's ledger and never will. But it is the field receiving the argument and passing it on, which is the function citation was standing in for.",
  "The claim this licenses is stated at the registry's precision rather than left in prose. It stands in the register of the parent work at C14:",
  ("q", "A mode of reception that transmits a work's argument without producing a citation registers nothing under the discipline's accounting, however widely it transmits. Where such a mode becomes a principal route by which a work is encountered, the reception of a contribution and the registration of that contribution come apart, and an instrument that counts citations ceases to measure what it was adopted to measure.",
   "Generalised from C4; qualifies D1 rather than supporting it."),
  "So the gap this dissertation identifies does not close. It opens at the other end as well. The credential certifies a forecast rather than a contribution, and the mechanism meant to register the contribution afterward is being routed around by a mode of reception that records nothing.",
 ]),
 (6, "The same technology at both ends", [
  "The summary described above is not an independent observer. The visibility that produced it was built with the same assistance: the structured metadata on the landing page, its machine-readable record, its indexing, and the search optimisation of the wider site.",
  "Where the technology has been most useful to this author is not in writing. It is in speaking to machines, and in teaching him to speak to them.",
  "Production and reception here run on one mechanism. The work was made with it and is being transmitted by it, and the author's standing in the scholarly record is being established by a system that never asks what credential he holds. That is the third strand of this dissertation occurring rather than being argued, and it is held at C16.",
 ]),
 (7, "What this costs the wager", [
  "This work is deposited alongside a public citation ledger, opened empty and dated before the deposit, on the stated wager that contribution is certified by use rather than by permission.",
  "If reception increasingly routes around citation, that ledger can stay empty while the work is read, summarised and argued with. The instrument could fail on its own terms while the thesis is vindicated by the very mechanism that defeated it.",
  "That outcome is named here rather than left for a referee to find. On this dissertation's own argument, it is also the more interesting of the two results.",
 ]),
 (8, "How it works", [
  "Two of the claims above are load-bearing for the parent work and are labelled in its registry. Neither is a claim about this document. Both are claims about the world, and this document is where they are argued. What follows shows each one working at each of the four pillars. The lettered items are that demonstration, not separate propositions, and they carry no labels of their own.",
  ("b", "C15. Disclosure of method is structural rather than ethical.",
   "An argument that an institution certifies something other than what it claims cannot conceal its own production without refuting itself. Where concealment is the mechanism under examination, disclosure of method is a requirement of the argument rather than an addition to it."),
  ("b", "a. Pillar I, the credential is decoupled from contribution.",
   "If the method here were hidden, a reader would have nothing to judge but the author's standing, which is the thing under examination. Showing the method is what lets the contribution be assessed without a credential standing in for it."),
  ("b", "b. Pillar II, the contribution can be made without permission.",
   "Nobody vouched for this work, so nothing external certifies it. The method has to be inspectable instead. Disclosure does the job the warrant would have done."),
  ("b", "c. Pillar III, the work of thought is the highest praxis.",
   "Disclosing the method is not a note attached to the thinking. It is the thinking, made available."),
  ("b", "d. Pillar IV, the word lands in the body.",
   "The Induction declares its method before performing it, on the finding that disclosure accompanied by a rationale does not remove the effect. Disclosing production applies that same move to how the text was made rather than to what it does to a reader."),
  ("b", "C16. Production and reception run on one mechanism.",
   "Where the same technology both makes a work and carries it to its readers, standing is established by a system that never asks what credential the author holds. The gate described at C5 and C6 is bypassed rather than satisfied."),
  ("b", "a. Pillar I, the credential is decoupled from contribution.",
   "The machine never consults the credential, so the decoupling stops being an argument and becomes the observable behaviour of the thing doing the transmitting."),
  ("b", "b. Pillar II, the contribution can be made without permission.",
   "The route to readers no longer passes a gatekeeper. Permission is not refused, it is not sought, because nobody is positioned to grant it."),
  ("b", "c. Pillar III, the work of thought is the highest praxis.",
   "What travels is the argument stripped of institutional signalling. The thought reaches readers and the affiliation does not, which is the ranking this pillar asserts, occurring without anyone intending it."),
  ("b", "d. Pillar IV, the word lands in the body.",
   "Transmission by this mechanism is unmediated. No institution frames the work before a reader meets it and no gatekeeper's apparatus sits between the prose and the person reading it. The conditions for the landing are set by the absence of that intervening layer."),
 ]),
]

CLOSING = [
  "Section 1 contains personal information whose inclusion is the author's decision and nobody else's. The case for keeping it is in the third paragraph of section 1. The case against is that it is permanent, public, and nobody would otherwise know.",
  "Section 4's list is partial and should be extended as the work continues rather than frozen here. A disclosure that stops recording errors on the day it is written is a disclosure about one day.",
  "C14, C15 and C16 are stated in full here so that this document refers to no proposition a reader cannot find. All three are in the registry of the parent work, which they took from 48 propositions to 51. The lettered items in section 8 are not propositions and carry no registry labels. They are one claim shown working at each pillar, and four labelled entries saying the same thing in four settings would break the rule the registry rests on, that every load-bearing claim is stated once.",
]


def esc(v):
    return html.escape(str(v), quote=True)


def _text(block):
    """The block as plain text with inline markup, for either renderer."""
    if isinstance(block, str):
        return block
    if block[0] == "b":
        return f"<strong>{block[1]}</strong> {block[2]}"
    return block[1]


# ------------------------------------------------------------------ the page
def landing():
    doi_line = (f'<a href="https://doi.org/{esc(W["doi_concept"])}">{esc(W["doi_concept"])}</a>'
                if W["doi_concept"] else '<span class="pending">not yet minted</span>')
    ver_line = (f'<a href="https://doi.org/{esc(W["doi"])}">{esc(W["doi"])}</a>'
                if W["doi"] else '<span class="pending">not yet minted</span>')
    status = ("Deposited." if W["deposited"] else "Pre-deposit.")
    stand = ("This is the full account of the method behind the dissertation it supplements."
             if W["deposited"] else
             "Not yet deposited and not yet indexed. It has no identifier, so it cannot be cited "
             "and should not be.")

    # Highwire tags. This page carries its own because this is its own work, not a
    # part of Orthopraxy. /thesis/propositions/ carries none because it IS part of
    # Orthopraxy. Do not "fix" this by stripping them.
    tags = f'''
<meta name="citation_title" content="{esc(W["title"])}">
<meta name="citation_author" content="{esc(W["author"])}">
<meta name="citation_publication_date" content="{esc(W["year"])}">
<meta name="citation_publisher" content="{esc(W["publisher"])}">
<meta name="citation_abstract_html_url" content="{W["base"]}/thesis/disclaimer/">'''
    if W["doi_concept"]:
        tags += f'\n<meta name="citation_doi" content="{esc(W["doi_concept"])}">'
    if W["pdf"]:
        tags += f'\n<meta name="citation_pdf_url" content="{esc(W["pdf"])}">'
    robots = "" if W["indexable"] else \
        '\n<meta name="robots" content="noindex, follow">'

    body = ""
    for num, title, blocks in SECTIONS:
        body += f'\n<h2 id="s{num}">{num} &middot; {esc(title)}</h2>\n'
        for b in blocks:
            if isinstance(b, tuple) and b[0] == "q":
                body += (f'<blockquote class="prop"><p>{b[1]}</p>\n'
                         f'<p class="prop-src">{b[2]}</p></blockquote>\n')
            else:
                body += f"<p>{_text(b)}</p>\n"
    body += '\n<h2 id="note">Note on this draft</h2>\n'
    body += "".join(f"<p>{p}</p>\n" for p in CLOSING)

    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(W["title"])} &middot; {esc(W["publisher"])}</title>
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png?v=2">
<link rel="icon" type="image/png" sizes="16x16" href="/favicon-16.png?v=2">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png?v=2">
<meta name="description" content="{esc(ABSTRACT)}">
<link rel="canonical" href="{W["base"]}/thesis/disclaimer/">{robots}{tags}
<meta property="og:type" content="article">
<meta property="og:title" content="{esc(W["title"])}">
<meta property="og:site_name" content="{esc(W["publisher"])}">
<meta property="og:url" content="{W["base"]}/thesis/disclaimer/">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,600&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/thesis/thesis.css?v=2">
</head>
<body>

<header class="masthead">
  <div class="wrap">
    <p class="kicker">{esc(W["publisher"])} &middot; Supplement</p>
    <h1>{esc(W["title"])}</h1>
    <p class="byline">{esc(W["author"])}</p>
    <p class="affil">{esc(W["publisher"])} &middot; {esc(W["year"])}</p>
    <nav class="routes-nav"><a href="/thesis/">Abstract</a><a href="/thesis/propositions/">Propositions</a><a href="/thesis/ledger/">Ledger</a><a href="/thesis/disclaimer/" aria-current="page">Disclaimer</a></nav>
    <div class="status">
      <strong>{status}</strong> {stand}
    </div>
  </div>
</header>

<main class="wrap">
<h2>Abstract</h2>
<p>{esc(ABSTRACT)}</p>

<h2>Record</h2>
<ul class="meta">
  <li><span class="k">Title</span><span class="v">{esc(W["title"])}</span></li>
  <li><span class="k">Author</span><span class="v">{esc(W["author"])}</span></li>
  <li><span class="k">ORCID</span><span class="v"><a href="https://orcid.org/{esc(W["orcid"])}">{esc(W["orcid"])}</a></span></li>
  <li><span class="k">Publisher</span><span class="v">{esc(W["publisher"])}</span></li>
  <li><span class="k">Year</span><span class="v">{esc(W["year"])}</span></li>
  <li><span class="k">Version</span><span class="v">{esc(W["version"])} &middot; draft {esc(W["draft"])}</span></li>
  <li><span class="k">Canonical DOI</span><span class="v">{doi_line}</span></li>
  <li><span class="k">This version</span><span class="v">{ver_line}</span></li>
  <li><span class="k">Supplements</span><span class="v"><a href="{W["parent_url"]}">{esc(W["parent_title"])}</a> &middot; <a href="https://doi.org/{esc(W["parent_doi"])}">{esc(W["parent_doi"])}</a></span></li>
  <li><span class="k">Licence</span><span class="v"><a href="{W["licence_url"]}">{esc(W["licence"])}</a>. Applies to the text of this work only.</span></li>
  <li><span class="k">Document</span><span class="v"><a href="{W["pdf"]}">Download the PDF</a> &middot; the text of this page as deposited</span></li>
</ul>
{body}
</main>

<footer class="wrap">
  <p>{esc(W["publisher"])} &middot; {esc(W["year"])} &middot; <a href="{W["licence_url"]}">{esc(W["licence"])}</a></p>
</footer>
</body>
</html>
'''


# ------------------------------------------------------------------- the PDF
def build_pdf(out_dir):
    """Built from the same SECTIONS the page is built from."""
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.units import mm
    from reportlab.lib.enums import TA_JUSTIFY
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer

    SERIF, BOLD, ITAL = "Times-Roman", "Times-Bold", "Times-Italic"
    S = {
     "title": ParagraphStyle("title", fontName=BOLD, fontSize=19, leading=23, spaceAfter=6),
     "author": ParagraphStyle("author", fontName=SERIF, fontSize=12, leading=16, spaceAfter=3),
     "meta": ParagraphStyle("meta", fontName=SERIF, fontSize=9.5, leading=14, spaceAfter=1.5),
     "status": ParagraphStyle("status", fontName=ITAL, fontSize=9.5, leading=13.5,
                              spaceBefore=13, spaceAfter=13, leftIndent=9, rightIndent=9),
     "h1": ParagraphStyle("h1", fontName=BOLD, fontSize=12.5, leading=16,
                          spaceBefore=20, spaceAfter=7),
     "body": ParagraphStyle("body", fontName=SERIF, fontSize=10.5, leading=15,
                            spaceAfter=9, alignment=TA_JUSTIFY),
     "prop": ParagraphStyle("prop", fontName=SERIF, fontSize=10.5, leading=15,
                            spaceAfter=3, alignment=TA_JUSTIFY, leftIndent=15),
     "src": ParagraphStyle("src", fontName=ITAL, fontSize=8.5, leading=12,
                           spaceAfter=11, leftIndent=15),
     "note": ParagraphStyle("note", fontName=SERIF, fontSize=9.5, leading=13.5,
                            spaceAfter=9, alignment=TA_JUSTIFY),
    }

    def clean(s):
        s = s.replace("<em>", "\x01i\x02").replace("</em>", "\x01/i\x02")
        s = s.replace("<i>", "\x01i\x02").replace("</i>", "\x01/i\x02")
        s = s.replace("<strong>", "\x01b\x02").replace("</strong>", "\x01/b\x02")
        s = re.sub(r"<[^>]+>", "", s)
        s = html.unescape(s)
        s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        return (s.replace("\x01i\x02", "<i>").replace("\x01/i\x02", "</i>")
                 .replace("\x01b\x02", "<b>").replace("\x01/b\x02", "</b>"))

    def footer(canvas, doc):
        canvas.saveState()
        canvas.setFont(SERIF, 8)
        canvas.setFillGray(0.4)
        canvas.drawString(22 * mm, 14 * mm,
                          f'{W["author"].split(",")[0]} {W["year"]}  ·  {W["version"]}')
        canvas.drawRightString(A4[0] - 22 * mm, 14 * mm, str(doc.page))
        canvas.restoreState()

    name = "pissarro-2026-disclaimer-machines-v1.pdf"
    path = out_dir / name
    doc = SimpleDocTemplate(str(path), pagesize=A4,
                            leftMargin=22 * mm, rightMargin=22 * mm,
                            topMargin=20 * mm, bottomMargin=24 * mm,
                            title=W["title"], author=W["author"],
                            subject=f'{W["publisher"]}, {W["year"]}, {W["version"]}')

    f = [Paragraph(clean(W["title"]), S["title"]),
         Paragraph(clean(W["author"]), S["author"])]
    for k, v in [("ORCID", W["orcid"]), ("Publisher", W["publisher"]), ("Year", W["year"]),
                 ("Version", W["version"]), ("Draft", W["draft"]),
                 ("Canonical DOI", W["doi_concept"] or "not yet minted"),
                 ("Supplements", f'{W["parent_title"]} ({W["parent_doi"]})'),
                 ("Licence", W["licence"])]:
        f.append(Paragraph(f"<b>{k}</b>  {clean(str(v))}", S["meta"]))
    f.append(Paragraph(clean(ABSTRACT), S["status"]))

    for num, title, blocks in SECTIONS:
        f.append(Paragraph(f"{num} &middot; {clean(title)}", S["h1"]))
        for b in blocks:
            if isinstance(b, tuple) and b[0] == "q":
                f.append(Paragraph(clean(b[1]), S["prop"]))
                f.append(Paragraph(clean(b[2]), S["src"]))
            else:
                f.append(Paragraph(clean(_text(b)), S["body"]))

    f.append(Paragraph("Note on this draft", S["h1"]))
    for p in CLOSING:
        f.append(Paragraph(clean(p), S["note"]))
    f.append(Spacer(1, 6))

    doc.build(f, onFirstPage=footer, onLaterPages=footer)
    return name, path
