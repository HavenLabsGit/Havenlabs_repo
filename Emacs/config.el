;;; $DOOMDIR/config.el -*- lexical-binding: t; -*-

(load! "config-ui") ;; UI-related settings like theme, fonts, etc.
(load! "config-treemacs") ;; Treemacs config settings
(load! "config-org") ;; Org mode, roam and UI settings

;; If you use `org' and don't want your org files in the default location below,
;; change `org-directory'. It must be set before org loads!
(setq org-directory "~/Nextcloud/Documents/org/")


;; Whenever you reconfigure a package, make sure to wrap your config in an
;; `after!' block, otherwise Doom's defaults may override your settings. E.g.
;;
;;   (after! PACKAGE
;;     (setq x y))
;;
;; The exceptions to this rule:
;;
;;   - Setting file/directory variables (like `org-directory')
;;   - Setting variables which explicitly tell you to set them before their
;;     package is loaded (see 'C-h v VARIABLE' to look up their documentation).
;;   - Setting doom variables (which start with 'doom-' or '+').
;;
;; Here are some additional functions/macros that will help you configure Doom.
;;
;; - `load!' for loading external *.el files relative to this one
;; - `use-package!' for configuring packages
;; - `after!' for running code after a package has loaded
;; - `add-load-path!' for adding directories to the `load-path', relative to
;;   this file. Emacs searches the `load-path' when you load packages with
;;   `require' or `use-package'.
;; - `map!' for binding new keys
;;
;; To get information about any of these functions/macros, move the cursor over
;; the highlighted symbol at press 'K' (non-evil users must press 'C-c c k').
;; This will open documentation for it, including demos of how they are used.
;; Alternatively, use `C-h o' to look up a symbol (functions, variables, faces,
;; etc).
;;
;; You can also try 'gd' (or 'C-c c d') to jump to their definition and see how
;; they are implemented.

;; -------------------------------------------------------------------------
;; GTAGS for C, C++, Java Programming Languages
;; -------------------------------------------------------------------------
;; Enable ggtags mode for languages such as C, C++, and Java
(add-hook 'c-mode-common-hook
          (lambda ()
            (when (derived-mode-p 'c-mode 'c++-mode 'java-mode)
              (ggtags-mode 1))))





;; -------------------------------------------------------------------------
;; VDIFF Setup for Diffing in Evil Mode
;; -------------------------------------------------------------------------
(require 'vdiff)
(require 'evil)
(evil-define-key 'normal vdiff-mode-map "," vdiff-mode-prefix-map)

(defvar hydra-ivy/docstring nil "Hydra Ivy docstring.")
(defvar hydra-ivy/params nil "Hydra Ivy params")
(defvar hydra-ivy/heads nil "Hydra Ivy docstring.")


(setq flycheck-pylintrc "~/home/rcjk/Nextcloud/Programming/Odoo/.pylintrc")

