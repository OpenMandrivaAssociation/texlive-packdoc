%global tl_name packdoc
%global tl_revision 73661

Name:		texlive-%{tl_name}
Epoch:		1
Version:	0.1
Release:	%{tl_revision}.1
Summary:	Document LaTeX packages in a consistent way
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/packdoc
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/packdoc.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/packdoc.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Requires:	texlive(enumitem)
Requires:	texlive(etoolbox)
Requires:	texlive(geometry)
Requires:	texlive(hyperref)
Requires:	texlive(marginnote)
Requires:	texlive(minted)
Requires:	texlive(nowidow)
Requires:	texlive(pgfopts)
Requires:	texlive(ragged2e)
Requires:	texlive(snaptodo)
Requires:	texlive(tcolorbox)
Requires:	texlive(tools)
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package offers a variety of features for documenting LaTeX
packages, ensuring consistent presentation, cross-referencing, and index
generation. It also supports version and change tracking to maintain a
consistent change history.

