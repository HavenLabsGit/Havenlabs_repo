
;; -------------------------------------------------------------------------
;; LSP (Language Server Protocol) Setup for Clang
;; -------------------------------------------------------------------------
;; Set arguments for clangd
(setq lsp-clients-clangd-args '("-j=3"
                                "--background-index"
                                "--clang-tidy"
                                "--completion-style=detailed"
                                "--header-insertion=never"
                                "--header-insertion-decorators=0"))

;; Hook LSP into C and C++ modes
(after! lsp-mode
  (add-hook 'c-mode-hook #'lsp)
  (add-hook 'c++-mode-hook #'lsp))

;; Optional: Disable file watchers to improve performance for large projects
(setq lsp-enable-file-watchers nil)

;; Optional: Set clangd priority if needed (commented out for now)
;; (after! lsp-clangd (set-lsp-priority! 'clangd 2))



;; -------------------------------------------------------------------------
;; LanguageTool Setup for Grammar Checking
;; -------------------------------------------------------------------------
;; Set the path for the LanguageTool JAR file for grammar checking
(setq langtool-language-tool-jar "~/.local/share/LanguageTool-6.6-SNAPSHOT/languagetool-commandline.jar")
(setq langtool-default-language "en-US")
(require 'langtool)


;;; config-python.el -*- lexical-binding: t; -*-

;; Set up Python environment with pipenv
(setq python-shell-interpreter "pipenv")

;; Use Pyenv for Python version management
(use-package! pyenv-mode
  :config
  (pyenv-mode-set "3.13.1"))  ;; Choose your desired version if using pyenv
