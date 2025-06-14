;; -------------------------------------------------------------------------
;; Personal Configuration
;; -------------------------------------------------------------------------
;; This is where you can place your personal configuration for Doom Emacs.
;; Remember, you don't need to run 'doom sync' after modifying this file.

;; -------------------------------------------------------------------------
;; User Info: Set your name and email here for GPG, email clients, and snippets
;; -------------------------------------------------------------------------
;; (setq user-full-name "Ryan Kalysten"
;;       user-mail-address "john@doe.com")

;; -------------------------------------------------------------------------
;; Font Settings
;; -------------------------------------------------------------------------
;; Set the primary and variable-pitch fonts for your Doom Emacs setup.
(setq doom-font (font-spec :family "ProggyVector" :size 18))  ;; Primary font
(setq doom-variable-pitch-font (font-spec :family "ETBembo" :size 28))  ;; Non-monospace font

;; -------------------------------------------------------------------------
;; Theme Settings
;; -------------------------------------------------------------------------
;; Set your preferred theme for Doom Emacs
(setq doom-theme 'gruvbox-dark-hard)  ;; Set a dark theme
(setq doom-themes-treemacs-theme 'doom-colors)  ;; Set Treemacs theme

;; -------------------------------------------------------------------------
;; Frame & Window Settings
;; -------------------------------------------------------------------------
;; Start Emacs in full screen mode
(add-to-list 'default-frame-alist '(fullscreen . maximized))
;;(set-frame-parameter (selected-frame) 'alpha '(90 . 95))
;;(add-to-list 'default-frame-alist '(alpha . (98 . 95)))
;; get rid of title bar
(add-to-list 'default-frame-alist '(undecorated . t))

;; -------------------------------------------------------------------------
;; Line Numbers
;; -------------------------------------------------------------------------
;; Display relative line numbers in all buffers
(setq display-line-numbers-type 'relative)


(setq +pretty-code-symbols nil)
