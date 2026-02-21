@ECHO OFF
pushd %~dp0

if "%SPHINXBUILD%" == "" (
	set SPHINXBUILD=sphinx-build
)
set SOURCEDIR=source
set BUILDDIR=_build

if "%1" == "" goto help

%SPHINXBUILD% -M %1 %SOURCEDIR% %BUILDDIR%
goto end

:help
echo Please use `make.bat ^<target^>` where target is one of:
echo   html   to build HTML docs
echo   rinoh  to build PDF docs with rinohtype

:end
popd
